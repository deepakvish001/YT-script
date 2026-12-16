"""Turn extracted line items into semantic blocks (headings, paragraphs, lists, code, images)."""
import json, html, re

B = "/tmp/claude-0/s/170451635683/scratchpad/build"
items = json.load(open(B + "/items.json"))

def txt(it):
    return "".join(p[1] for p in it["parts"])

# ---- drop page-1 title/image and old table of contents --------------------------------
out = []
skip = False
for it in items:
    if it["page"] == 1 and (it["t"] == "img" or (it["t"] == "line" and it["head"] == "title")):
        continue
    if it["t"] == "line" and it["head"] and txt(it).strip() == "Table of Content":
        skip = True
    if skip and it["t"] == "line" and it["head"] and txt(it).strip() == "Learning and Mastering":
        skip = False
    if not skip:
        out.append(it)
items = out

def inline_html(parts):
    h = []
    for st, t in parts:
        if st == "code":
            t = t.strip()
            if not t:
                continue
            h.append(("code", t))
        else:
            h.append((st, t))
    s = ""
    for st, t in h:
        e = html.escape(t.replace("\xa0", " "), quote=False)
        if st == "code":
            s += f"<code>{e}</code>"
        elif st == "b":
            s += f"<strong>{e}</strong>"
        elif st == "i":
            s += f"<em>{e}</em>"
        elif st == "bi":
            s += f"<strong><em>{e}</em></strong>"
        else:
            s += e
    s = re.sub(r"</strong>(\s*)<strong>", r"\1", s)
    s = re.sub(r"</em>(\s*)<em>", r"\1", s)
    return s

def join(a, b):
    if not a:
        return b
    if a.endswith("-") or a.endswith("–") or a.endswith(" ") or b.startswith(" "):
        return a + b
    return a + " " + b

# ---- page-last / page-first markers ---------------------------------------------------
for i, it in enumerate(items):
    it["last_on_page"] = i + 1 >= len(items) or items[i + 1]["page"] != it["page"]
    it["first_on_page"] = i == 0 or items[i - 1]["page"] != it["page"]

blocks = []
cur = None  # current paragraph-ish block

def flush():
    global cur
    if cur:
        blocks.append(cur)
    cur = None

TERM = tuple('.!?:"”)’\'')

def level_of_bullet(x):
    return 1 if x < 90 else (2 if x < 110 else 3)

def text_x_for_level(lv):
    return {1: 94, 2: 115, 3: 136}[lv]

prev = None
for it in items:
    t = it["t"]
    if t == "img":
        flush(); blocks.append({"k": "img", "src": it["src"], "w": it["w"], "h": it["h"], "page": it["page"]}); prev = it; continue
    if t == "hr":
        flush(); prev = it; continue  # section dividers dropped; headings carry structure
    if t == "code":
        if cur and cur["k"] == "code" and (cur["box"] == it["box"] or (prev and prev["t"] == "code" and prev.get("last_on_page") and it.get("first_on_page"))):
            pl = cur["lines"][-1]
            if it["ind0"] and len(pl) >= it["cols"] - 3 and not re.match(r"(def|class|return|if|for|while|#)\b", it["text"]) and prev and prev["t"] == "code" and not it.get("first_on_page"):
                cur["lines"][-1] = pl + it["text"]
            else:
                cur["lines"].append(it["text"])
            cur["box"] = it["box"]
        else:
            flush(); cur = {"k": "code", "lines": [it["text"]], "box": it["box"], "page": it["page"]}
        prev = it; continue
    # text line
    h = inline_html(it["parts"])
    plain = txt(it)
    if it["head"]:
        lvl = it["head"]
        if cur and cur["k"] == lvl and prev and prev["t"] == "line" and prev["head"] == lvl and (it["y"] - prev["y1"] < 6 or (prev["last_on_page"] and it["first_on_page"])):
            cur["html"] = join(cur["html"], h); cur["text"] = join(cur["text"], plain)
        else:
            flush(); cur = {"k": lvl, "html": h, "text": plain.strip(), "page": it["page"]}
        prev = it; continue
    x = it["x"]
    gap = it["y"] - prev["y1"] if prev and prev["t"] == "line" and prev["page"] == it["page"] else 99
    cross = prev is not None and prev["t"] == "line" and prev["last_on_page"] and it["first_on_page"]
    m = re.match(r"^\s*(\d+)\.\s", plain)
    if it["bullet"]:
        lv = level_of_bullet(it["bullet"][0])
        flush(); cur = {"k": "li", "lv": lv, "ord": False, "html": h, "page": it["page"], "quote": it["quote"], "x": x}
    elif m and x < 90 and not it["quote"]:
        flush()
        h2 = re.sub(r"^\s*\d+\.\s*", "", h, count=1)
        cur = {"k": "li", "lv": 1, "ord": True, "num": int(m.group(1)), "html": h2, "page": it["page"], "quote": False, "x": 98 if int(m.group(1)) >= 10 else 94}
    elif m and x >= 90 and not it["quote"] and cur and cur["k"] == "li" and x < cur.get("x", 0) + 4:
        flush()
        h2 = re.sub(r"^\s*\d+\.\s*", "", h, count=1)
        cur = {"k": "li", "lv": 2, "ord": True, "num": int(m.group(1)), "html": h2, "page": it["page"], "quote": False, "x": x + 17}
    else:
        cont = False
        if cur and cur["k"] in ("p", "li") and cur.get("quote") == it["quote"]:
            if cur["k"] == "li" and abs(x - cur["x"]) <= 6 and (gap < 7 or cross):
                cont = True
            elif cur["k"] == "p" and abs(x - cur["x"]) <= 3 and (gap < 7 or (cross and not cur["text"].rstrip().endswith(TERM))):
                cont = True
        if cont:
            cur["html"] = join(cur["html"], h)
            if "text" in cur:
                cur["text"] = join(cur["text"], plain)
        else:
            # indented paragraph inside a list item = extra paragraph of that item
            flush()
            cur = {"k": "p", "html": h, "text": plain, "x": x, "page": it["page"], "quote": it["quote"], "indent": x >= 90 and not it["quote"]}
    prev = it
flush()

json.dump(blocks, open(B + "/blocks.json", "w"), indent=0)
print(len(blocks))
