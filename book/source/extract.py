"""Extract structured blocks from the Notion-exported book PDF."""
import pymupdf as fitz, json, html, re, os, sys

F = "/mnt/user-data/uploads/73fc3865-4b31-4da1-a494-8a5317ff4ae4/Introduction_to_Decode_Your_Coding_Interview.pdf"
OUT = "/tmp/claude-0/s/170451635683/scratchpad/build"
os.makedirs(OUT + "/img", exist_ok=True)

BOLD = {10, 11, 25, 26, 522, 654}
ITAL = {559, 580, 522, 654}
HEAD = {6: "title", 7: "title", 512: "h1", 513: "h1", 18: "h2", 19: "h2", 416: "h3", 417: "h3"}

def xref(font):
    m = re.match(r"Type3 \((\d+) 0 R\)", font)
    return int(m.group(1)) if m else None

def is_mono(font):
    return "Mono" in font

doc = fitz.open(F)
items = []  # flat stream of (kind, data)

def close(a, b, t=1.5):
    return abs(a - b) <= t

for pno, page in enumerate(doc):
    pn = pno + 1
    draws = page.get_drawings()
    codeboxes, quotes, rules, bullets = [], [], [], []
    for d in draws:
        r = d["rect"]
        fill = d.get("fill")
        if fill and round(fill[0], 2) in (0.53, 0.96) and r.width > 400 and r.height > 18:
            codeboxes.append((r, round(fill[0], 2)))
        elif fill and round(fill[0], 2) == 0.22 and r.width < 3 and r.height > 10:
            quotes.append(r)
        elif fill and round(fill[0], 2) == 0.22 and r.height < 1.5 and r.width > 400:
            rules.append(r)
        elif r.width < 6 and r.height < 6 and r.x0 > 75:
            bullets.append((r, d["type"]))
    pd = page.get_text("dict")
    els = []
    for b in pd["blocks"]:
        if b["type"] == 1:
            bb = fitz.Rect(b["bbox"])
            if bb.width < 40:  # tiny icon
                continue
            els.append({"y": bb.y0, "kind": "img", "bbox": bb, "xref_img": b})
            continue
        for l in b["lines"]:
            bb = fitz.Rect(l["bbox"])
            if bb.y0 > 745:
                continue
            els.append({"y": bb.y0, "kind": "line", "bbox": bb, "spans": l["spans"]})
    for r in rules:
        els.append({"y": r.y0, "kind": "hr", "bbox": r})
    els.sort(key=lambda e: (round(e["y"]), e["bbox"].x0))

    for e in els:
        bb = e["bbox"]
        if e["kind"] == "img":
            b = e["xref_img"]
            name = f"p{pn:03d}_{int(bb.y0)}.png"
            pix = page.get_pixmap(clip=bb, dpi=300)
            pix.save(f"{OUT}/img/{name}")
            items.append({"t": "img", "src": "img/" + name, "w": bb.width, "h": bb.height, "page": pn, "y": bb.y0})
            continue
        if e["kind"] == "hr":
            items.append({"t": "hr", "page": pn, "y": bb.y0})
            continue
        spans = e["spans"]
        # code line?
        box = next((c for c in codeboxes if c[0].y0 - 1 <= bb.y0 and bb.y1 <= c[0].y1 + 1), None)
        if box and all(is_mono(s["font"]) for s in spans if s["text"].strip()):
            r, kindc = box
            size = spans[0]["size"]
            cw = size * 0.6021
            base = r.x0 + (10 if kindc == 0.53 else 12)
            txt = "".join(s["text"] for s in spans)
            lead = len(txt) - len(txt.lstrip(" "))
            ind = max(0, round((bb.x0 - base) / cw)) if lead == 0 else 0
            cols = int((r.width - 2 * (base - r.x0)) / cw)
            items.append({"t": "code", "text": " " * ind + txt, "box": (pn, round(r.y0)), "page": pn, "y": bb.y0, "cols": cols, "ind0": ind == 0 and lead == 0})
            continue
        # build inline html
        parts = []
        f0 = None
        for s in spans:
            t = s["text"]
            if t == "":
                continue
            x = xref(s["font"])
            if f0 is None and t.strip():
                f0 = x if x is not None else s["font"]
            if is_mono(s["font"]):
                st = "code"
            else:
                st = ("b" if x in BOLD else "") + ("i" if x in ITAL else "")
            parts.append((st, t))
        # merge consecutive same-style parts
        merged = []
        for st, t in parts:
            if merged and merged[-1][0] == st:
                merged[-1][1] += t
            elif merged and st in ("b", "i", "bi") and not t.strip() and merged[-1][0] != "code":
                merged[-1][1] += t
            else:
                merged.append([st, t])
        level = HEAD.get(f0) if isinstance(f0, int) else None
        quote = any(q.y0 - 2 <= bb.y0 and bb.y1 <= q.y1 + 2 for q in quotes)
        bul = next((bt for bt in bullets if bb.y0 - 2 <= bt[0].y0 <= bb.y1 + 2 and bt[0].x0 < bb.x0), None)
        color = spans[0]["color"]
        items.append({"t": "line", "parts": merged, "head": level, "x": round(bb.x0), "y": bb.y0, "y1": bb.y1,
                      "page": pn, "quote": quote,
                      "bullet": (round(bul[0].x0), bul[1]) if bul else None,
                      "gray": color == 0x7d7a75, "size": round(spans[0]["size"], 1)})

json.dump(items, open(OUT + "/items.json", "w"), indent=0)
print(len(items))
