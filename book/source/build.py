"""Build the launch-ready book PDF from blocks.json."""
import json, re, html, os, io
from pygments import highlight
from pygments.lexers import PythonLexer, JavascriptLexer, JavaLexer, TextLexer, CppLexer
from pygments.formatters import HtmlFormatter
import weasyprint
import pymupdf as fitz

S = "/tmp/claude-0/s/170451635683/scratchpad"
B = S + "/build"
blocks = json.load(open(B + "/blocks.json"))
import sys
sys.path.insert(0, S)
from overrides import OV, HEAD_RENAME_EXTRA, CHAPTER_RENAME, CODE_OV, CREDITS
import newcontent as NC
_FIX = S + "/work/code/fixes.json"
if os.path.exists(_FIX):
    for _k, _v in json.load(open(_FIX)).items():
        assert blocks[int(_k)]["k"] == "code", f"fix target {_k} is not a code block"
        blocks[int(_k)]["lines"] = _v.rstrip("\n").split("\n")
    print("applied code fixes:", sorted(int(k) for k in json.load(open(_FIX))))
for _i, _pairs in CODE_OV.items():
    _src = "\n".join(blocks[_i]["lines"])
    for _a, _b in _pairs:
        assert _a in _src, f"code edit target not found in block {_i}: {_a}"
        _src = _src.replace(_a, _b)
    blocks[_i]["lines"] = _src.split("\n")
for _i, _v in OV.items():
    if _v is None:
        blocks[_i]["k"] = "skip"
    else:
        blocks[_i]["html"] = _v
        blocks[_i]["text"] = re.sub("<[^>]+>", "", _v)

TITLE = "Decode Your Coding Interview"
SUB = "Master the Skills, Land Your Dream Job"
AUTHOR = "Deepak Vishwakarma"

# ------------------------------------------------------------------ text edits
EDITS = [
    (r"a2nd C", "and C"),
    (r"To start this journey, you'll need to read an article I wrote called \"How We Learn - How To Be Great, Talented and Skilled\.\"",
     "Here is the short version of what research tells us about how skills are built."),
    (r"Now that you've read the article, let's break down the important stuff:", "Let's break down the important stuff:"),
    (r"The article talks about having a personal teacher\. This course and other resources are like your online teachers",
     "Research on expertise keeps returning to the value of a personal teacher. Books, courses and other resources are like your online teachers"),
    (r"pay close attention to this course and hold", "pay close attention to this book and hold"),
    (r"\(Note: I might offer personal coaching, but it could cost a bit more\. If you're interested, get in touch with me\.\)",
     "(If you would like one-on-one guidance, I mentor students through Topmate. You will find the details in the About the Author section at the end of this book.)"),
    (r"This course is here to help you", "This book is here to help you"),
    (r"Then, let the algorithm evolve from there\.\s*I can credit this method to helping me pass the Google hiring committee\..*?finish the algorithm on time\.",
     "Then, let the algorithm evolve from there. I have watched this one habit rescue more mock interviews than any trick I know. "
     "A student sits in front of a question that looks simple, freezes, and has no insight at all. The ones who recover are the ones who simply start: "
     "they take the most basic premise, walk through an example step by step, and let the process hand them the ideas. Most of them finish the algorithm on time."),
    (r"the \"How To Solve Problems\" steps", "the four steps from @@CH[Problem-Solving Basics]@@"),
    (r"mentioned in the \"How To Solve Problems\" section", "described in Chapters @@N[Problem-Solving Basics]@@ and @@N[The Four Steps in Practice]@@"),
    (r"\"How To Solve Problems\.\"", "Chapters @@N[Problem-Solving Basics]@@ and @@N[The Four Steps in Practice]@@."),
    (r"as outlined in The Algorithm Practice Process,", "as outlined in @@CH[Practicing Algorithms]@@,"),
    (r"following the steps in the Algorithm Practice Process section", "following the steps in @@CH[Practicing Algorithms]@@"),
    (r"Follow the advice given in The System Design Interview section\.", "Follow the advice given in Part IV."),
    (r"with the provided course examples", "with the worked examples in Part III"),
    (r"Let's dive a little more into the details", "Let's look more closely at the details"),
    (r"^Cool\. We sorted", "Good. We sorted"),
    (r"The Math\.max in line 13", "The <code>max()</code> call on line 10"),
    (r"This set of articles I authored covers", "A set of articles covering"),
    (r"\bdelves into\b", "goes into"),
    (r"\bdelve into\b", "dig into"),
    (r"\bdelving into\b", "digging into"),
    (r"\bdelved into\b", "explored"),
    (r"you're about to embark on a journey", "you're about to set out on a long trip"),
    (r"Thank you for embarking on this journey with us\.", "Thank you for reading."),
]
HEAD_RENAME = {
    "Mastering Problem Solving: Unveiling the Four Steps": "Mastering Problem Solving: The Four Steps",
    "The Four Steps Unveiled": "The Four Steps in Detail",
    "Unveiling the Solution:": "Finding the Solution:",
    "The Basic of Practice": "The Basics of Practice",
}

HEAD_RENAME.update(HEAD_RENAME_EXTRA)

def edit(h):
    for a, b in EDITS:
        h = re.sub(a, b, h, flags=re.S)
    return h

# ------------------------------------------------------------------ structure
PARTS = {
    "__start__": ("I", "Foundations", "How learning works, what a tech interview really looks like, and the vocabulary you need before you solve a single problem."),
    "Mastering Problem-Solving: Basics": ("II", "The Problem-Solving Method", "A four-step system for any algorithm question, and a practice blueprint that makes the system stick."),
    "Two Sum": ("III", "Worked Problems", "Seven problems solved slowly and in full, including the wrong turns. Try each one yourself before you read on."),
    "Approaching System Design Interviews": ("IV", "System Design and HR Interviews", "How to approach open-ended design questions, a complete backend example, and how to handle behavioral and HR rounds."),
    "Book Checklist for Acing Your Technical Interview": ("V", "Practice, Plans and Resources", "Checklists, a weekly practice plan, question lists and further reading."),
}
CHAPTERS = {  # heading text -> chapter title
    "__start__": "Introduction",
    "Tech Interviews: What to Expect": None,
    "Getting to Know the Terminology": None,
    "Mastering Problem-Solving: Basics": None,
    "Mastering Problem Understanding: Your Game-Changing First Step": "The Four Steps in Practice",
    "The Algorithm Practice Blueprint": None,
    "Two Sum": None, "Missing Numbers": None, "Obstacle Grid": None, "Rotate List": None,
    "No Repeating Characters": None, "Point To Next": None, "Jump Game": None,
    "Approaching System Design Interviews": None, "System Design Concepts and Breakdown": None,
    "Executing the Plan in System Design Interviews": None,
    "Book Checklist for Acing Your Technical Interview": "Checklist for Acing Your Technical Interview",
    "Less Content, More Practice: Focus on Action": None,
    "Example Practice Schedule:": "Example Practice Schedule",
    "Algorithm Questions:": "Choosing Algorithm Questions",
    "Exploring Various Learning Resources": "Learning Resources",
}
# a chapter whose first heading should stay as the first section (h2) inside the new chapter
KEEP_AS_SECTION = {"Mastering Problem Understanding: Your Game-Changing First Step"}
PROBLEMS = {"Two Sum", "Missing Numbers", "Obstacle Grid", "Rotate List", "No Repeating Characters", "Point To Next", "Jump Game"}
CANON = {"Understand The Problem", "Coming Up With The Solution", "Can we do better?", "Writing The Solution", "Testing / Reflection"}

CHAPTERS.update(CHAPTER_RENAME)

def norm(t):
    return re.sub(r"\s+", " ", t.replace("\xa0", " ")).strip()

# ------------------------------------------------------------------ code
fmt = HtmlFormatter(nowrap=True)
def code_html(lines, lexer=None):
    src = "\n".join(l.rstrip() for l in lines)
    s = src
    if re.search(r"^\s*(def |class \w+:|print\(|import |from \w+ import)|:\s*$", s, re.M):
        lx = PythonLexer()
    elif re.search(r"\bfunction\b|=>|\bconst\b|\blet\b", s):
        lx = JavascriptLexer()
    elif re.search(r"\b(public|private|class|void|int|TreeNode|ListNode)\b.*[;{]", s):
        lx = JavaLexer()
    else:
        lx = TextLexer()
    if lexer == "cpp":
        lx = CppLexer()
    elif lexer == "java":
        lx = JavaLexer()
    longest = max(len(l) for l in lines)
    cls = " wider" if longest > 73 else (" wide" if longest > 64 else "")
    return f'<pre class="code{cls}"><code>{highlight(src, lx, fmt).rstrip()}</code></pre>'

# ------------------------------------------------------------------ assemble body
chapters = []   # list of dict(part, title, id, html list)
parts_seen = []
out = []
state = {"list": [], "chapter": None, "problem": False, "quote": None}

def close_lists(to=0):
    while len(state["list"]) > to:
        t = state["list"].pop()
        out.append("</li></" + t + ">")

def close_quote():
    if state["quote"] is not None:
        out.append("</div>")
        state["quote"] = None

chap_no = 0
def emit_practice():
    prev = state.get("chapter")
    if prev in NC.PRACTICE:
        heading(2, "Practice Problems")
        out.append(f"<p>{NC.PRACTICE_INTRO}</p>")
        rows = "".join(f"<tr><td>{n}</td><td>{t}</td><td>{d}</td></tr>" for n, t, d in NC.PRACTICE[prev])
        out.append('<table class="tbl"><thead><tr><th>LeetCode #</th><th>Problem</th><th>Level</th></tr></thead>'
                   f"<tbody>{rows}</tbody></table>")

def emit_custom(spec):
    new_chapter(spec["title"])
    state["problem"] = False
    for kind, val in spec["body"]:
        if kind == "h2":
            heading(2, val)
        elif kind == "h3":
            heading(3, val)
        elif kind == "code":
            close_lists(); close_quote(); out.append(code_html(val.split("\n")))
        else:
            close_lists(); close_quote(); out.append(val)

INSERT_BEFORE = {
    "Getting to Know the Terminology": [NC.CH_OA],
    "Book Checklist for Acing Your Technical Interview": [NC.CH_URL, NC.CH_HR],
}

def new_chapter(title, part=None):
    global chap_no
    close_lists(); close_quote()
    emit_practice()
    close_lists(); close_quote()
    if part:
        pid = f"part-{part[0]}"
        out.append(f'<section class="part" id="{pid}"><div class="part-label">Part {part[0]}</div>'
                   f'<h1 class="part-title">{html.escape(part[1])}</h1></section>')
        parts_seen.append({"num": part[0], "title": part[1], "id": pid, "chapters": []})
    chap_no += 1
    cid = f"ch-{chap_no}"
    out.append(f'<section class="chapter" id="{cid}"><div class="chap-label">Chapter {chap_no}</div>'
               f'<h1 class="chap-title">{html.escape(title)}</h1></section><!--INCH:{cid}-->')
    parts_seen[-1]["chapters"].append({"num": chap_no, "title": title, "id": cid, "sections": []})
    state["chapter"] = title

sec_no = 0
def heading(level, text, inner=None):
    global sec_no
    state["fresh"] = False
    close_lists(); close_quote()
    text = norm(text)
    if text in HEAD_RENAME:
        text = HEAD_RENAME[text]; inner = None
    sec_no += 1
    sid = f"s-{sec_no}"
    inner = inner or html.escape(text)
    out.append(f'<h{level} id="{sid}">{inner}</h{level}>')
    if level == 2:
        parts_seen[-1]["chapters"][-1]["sections"].append({"title": re.sub("<[^>]+>", "", inner), "id": sid})

RES = re.compile(r"^(.*?\((?:Book|Article|Video|Tool|Course(?: / Articles)?)\))\s+(.+)$", re.S)
closing = []
in_closing = False

def emit_li(b):
    lv = b["lv"]
    tag = "ol" if b["ord"] else "ul"
    close_quote()
    while len(state["list"]) > lv:
        close_lists(len(state["list"]) - 1)
    if len(state["list"]) == lv:
        if state["list"][-1] != tag:
            close_lists(lv - 1)
        else:
            out.append("</li>")
    while len(state["list"]) < lv:
        start = f' start="{b["num"]}"' if b["ord"] and b.get("num", 1) != 1 else ""
        cls = ' class="d%d"' % (len(state["list"]) + 1)
        out.append(f"<{tag}{cls}{start}>")
        state["list"].append(tag)
    h = edit(b["html"])
    m = RES.match(h)
    if m and state["chapter"] == "Learning Resources":
        h = f'<span class="res-title">{m.group(1)}</span> <span class="res-desc">{m.group(2)}</span>'
    h = re.sub(r"\s+Equivalent:\s*", '<br><span class="eq">Equivalent:</span> ', h)
    out.append(f"<li>{h}")

first = True
for i, b in enumerate(blocks):
    k = b["k"]
    if k == "skip":
        continue
    if first:
        new_chapter("Introduction", PARTS["__start__"])
        first = False
    if k in ("h1", "h2", "h3"):
        t = norm(b["text"])
        if t in CHAPTERS:
            for spec in INSERT_BEFORE.get(t, []):
                emit_custom(spec)
            title = CHAPTERS[t] or t
            new_chapter(title, PARTS.get(t))
            state["problem"] = t in PROBLEMS
            state["fresh"] = t in PROBLEMS
            if t in KEEP_AS_SECTION:
                heading(2, t)
            continue
        if state["problem"]:
            if t == "Understand The Problem" and state.get("credited") != state["chapter"]:
                close_lists(); close_quote()
                out.append(f'<p class="credit">Problem adapted from {CREDITS[state["chapter"]]}.</p>')
                state["credited"] = state["chapter"]
            if k == "h2" and t in CANON:
                heading(2, t)
            elif k == "h3" and (t.startswith("Given") or t.startswith("Example")):
                close_lists(); out.append(f'<p class="problem-statement">{html.escape(t)}</p>')
            else:
                heading(4, t, edit(b["html"]))
            continue
        lvl = {"h1": 2, "h2": 2, "h3": 3}[k]
        if state["chapter"] == "Learning Resources" and k == "h2":
            lvl = 3
        heading(lvl, t.rstrip(":") if k == "h1" else t, None if k == "h1" else edit(b["html"]))
        continue
    if k == "code":
        if state["list"]:
            out.append(code_html(b["lines"]))  # code inside list item
        else:
            close_quote(); out.append(code_html(b["lines"]))
        continue
    if k == "img":
        close_lists(); close_quote()
        tall = b["h"] / b["w"] > 1.15
        _svg = S + "/work/svg/" + os.path.basename(b["src"]).replace(".png", ".svg")
        if os.path.exists(_svg):
            b = dict(b, src=_svg)
        if tall:
            tag = f'<img src="{b["src"] if b["src"].startswith("/") else B + "/" + b["src"]}" style="height:2.1in">'
        else:
            pct = min(88, round(b["w"] / 468 * 88))
            tag = f'<img src="{b["src"] if b["src"].startswith("/") else B + "/" + b["src"]}" style="width:{pct}%">'
        prev_b = blocks[i - 1] if i > 0 else None
        if prev_b and prev_b["k"] == "img" and out and out[-1].startswith("<figure"):
            imgs = re.findall(r"<img [^>]+>", out[-1]) + [tag]
            n = len(imgs)
            fixed = []
            for im in imgs:
                if "height:" in im:
                    fixed.append(im)
                else:
                    w = int(re.search(r"width:(\d+)%", im).group(1))
                    fixed.append(re.sub(r"width:\d+%", f"width:{min(w, int(94 / n))}%", im))
            out[-1] = "<figure>" + "".join(fixed) + "</figure>"
        else:
            out.append(f'<figure>{tag}</figure>')
        continue
    if k == "li":
        emit_li(b)
        continue
    if k == "p":
        h = edit(b["html"])
        if h.startswith("Congratulations on completing"):
            in_closing = True
        if in_closing:
            closing.append(h)
            continue
        if b.get("quote"):
            close_lists()
            if state["quote"] is None:
                out.append('<div class="note">')
                state["quote"] = True
            h = re.sub(r"^(<strong>)?Note(</strong>)?\s*:\s*(</strong>)?\s*", '<span class="note-label">Note</span> ', h)
            h = re.sub(r"([.!?])\s*Note:\s*", r"\1</p><p>", h)
            out.append(f"<p>{h}</p>")
            continue
        if b.get("indent") and state["list"]:
            out.append(f'<p class="li-p">{h}</p>')
            continue
        close_lists(); close_quote()
        if state.get("fresh") and (h.startswith("<strong>") or h.strip().startswith("Example")):
            out.append(f'<p class="problem-statement">{h}</p>')
            continue
        # bold-only short lines act as run-in headings
        if re.fullmatch(r"<strong>[^<]{2,80}</strong>", h.strip()) and h.strip().endswith(":</strong>"):
            out.append(f'<p class="runin">{h}</p>')
        else:
            out.append(f"<p>{h}</p>")
close_lists(); close_quote()
body_html = "\n".join(out)

def smart(text, prev):
    o = []
    for ch in text:
        if ch == '"':
            ch = "\u201c" if (prev == "" or prev in " \n\t([{\u2013\u2014/") else "\u201d"
        elif ch == "'":
            ch = "\u2018" if (prev == "" or prev in " \n\t([{\u2013\u2014\u201c") else "\u2019"
        o.append(ch); prev = ch
    return "".join(o), prev

def polish(h):
    h = re.sub(r"</code>\s+([.,;:!?)])", r"</code>\1", h)
    h = re.sub(r"\(\s+<code>", "(<code>", h)
    h = re.sub(r"(\w)\s+</strong>", r"\1</strong> ", h)
    parts = re.split(r"(<pre.*?</pre>|<code>.*?</code>|<[^>]+>)", h, flags=re.S)
    res, prev = [], ""
    for seg in parts:
        if seg.startswith("<"):
            res.append(seg)
            if seg.startswith("<code>"):
                prev = "x"
            elif re.match(r"</?(p|li|h\d|div|ul|ol|br|section|figure)", seg):
                prev = ""
            continue
        t = html.unescape(seg)
        t, prev = smart(t, prev)
        res.append(html.escape(t, quote=False))
    return "".join(res)

def fill_placeholders(h):
    for p in parts_seen:
        for c in p["chapters"]:
            box = ""
            if p["num"] != "III" and len(c["sections"]) >= 2:
                lis = " &nbsp;·&nbsp; ".join(html.escape(html.unescape(x["title"]).rstrip(":")) for x in c["sections"])
                box = f'<p class="inthis"><span class="inthis-h">In this chapter</span>{lis}</p>'
            h = h.replace(f"<!--INCH:{c['id']}-->", box)
    return h

def resolve_tokens(h):
    nums = {c["title"]: c["num"] for p in parts_seen for c in p["chapters"]}
    def rep(m):
        kind, title = m.group(1), m.group(2)
        if title not in nums:
            raise KeyError(f"chapter reference to unknown chapter: {title}")
        return f"Chapter {nums[title]}" if kind == "CH" else str(nums[title])
    return re.sub(r"@@(CH|N)\[(.+?)\]@@", rep, h)

body_html = polish(resolve_tokens(fill_placeholders(body_html)))
# ------------------------------------------------------------------ appendices
def render_items(items):
    h = []
    for kind, val in items:
        if kind in ("h2", "h3"):
            h.append(f"<{kind}>{html.escape(val)}</{kind}>")
        elif kind == "code":
            h.append(code_html(val.split("\n")))
        else:
            h.append(val)
    return "\n".join(h)

APPX = ('<section class="backmatter" id="appA"><h1 class="bm-title">Appendix A: Cheat Sheets</h1>'
        + render_items(NC.APPENDIX_A) + "</section>")
SLUGS = [("Two Sum", "two_sum"), ("Missing Numbers", "missing_numbers"), ("Obstacle Grid", "obstacle_grid"),
         ("Rotate List", "rotate_list"), ("No Repeating Characters", "no_repeating_characters"),
         ("Point To Next", "point_to_next"), ("Jump Game", "jump_game")]
APPDIR = S + "/work/code/appendix"
if all(os.path.exists(f"{APPDIR}/{sl}.{ext}") for _, sl in SLUGS for ext in ("cpp", "java")):
    parts_b = ['<section class="backmatter" id="appB"><h1 class="bm-title">Appendix B: Solutions in C++ and Java</h1>',
               "<p>Most code in this book is in Python. Many students in India interview in C++ or Java, so here are the final solutions to the seven worked problems in both languages. Each one follows the same algorithm as the Python version in its chapter, and each has been compiled and tested.</p>"]
    for title, sl in SLUGS:
        parts_b.append(f"<h2>{html.escape(title)}</h2>")
        for lang, ext, lx in (("C++", "cpp", "cpp"), ("Java", "java", "java")):
            src = open(f"{APPDIR}/{sl}.{ext}").read().rstrip("\n")
            parts_b.append(f'<p class="appx-lang">{lang}</p>' + code_html(src.split("\n"), lexer=lx))
    parts_b.append("</section>")
    APPX += "\n".join(parts_b)
else:
    print("WARNING: appendix B sources missing, appendix B skipped")
APPX = polish(resolve_tokens(APPX))

# ------------------------------------------------------------------ back matter
SIGNOFF = '<p class="signoff">Deepak Vishwakarma<br>Varanasi, December 2026</p>'
back = f"""
<section class="backmatter" id="closing"><h1 class="bm-title">Closing Words</h1>
{''.join(f'<p>{c}</p>' for c in closing)}
{SIGNOFF}
</section>

{APPX}
<section class="backmatter" id="ack"><h1 class="bm-title">Acknowledgements</h1>
<p>This book was shaped by the students I have taught since 2019: in classrooms at Chitkara University, in workshops across more than two hundred colleges, in ByteSkill batches, and now at Baderia Global Institute in Jabalpur. Your questions, and especially your wrong answers, showed me exactly where explanations break. Thank you.</p>
<p>Thank you to the teams I learned from at GeeksforGeeks, HackerEarth, Unstop, upGrad and Scaler. Years of writing problems, editorials and learning material with you taught me what makes an explanation stick, and what makes a student close the tab.</p>
<p>To my family, for their patience through the late nights, and for believing in this work in 2020, when the year gave us every reason to worry.</p>
<p>And to every reader who has received a rejection, a &ldquo;we&rsquo;ll get back to you&rdquo; that never came, or an offer that was taken back: keep going. This book is for you.</p>
</section>

<section class="backmatter" id="author"><h1 class="bm-title">About the Author</h1>
<p class="lead"><strong>Deepak Vishwakarma</strong> is the founder of Parikshaa AI, an AI-powered assessment and proctoring platform that helps engineering colleges run coding tests, skill assessments and campus placement drives. He also leads technical training at Baderia Global Institute of Engineering &amp; Management in Jabalpur, where he teaches data structures and algorithms, full-stack development, AI/ML and generative AI, and leads a team of trainers.</p>
<p>Over more than seven years he has worked on both sides of technical hiring and education. He wrote over 150 articles and editorials for GeeksforGeeks, where he was named Best Technical Content Writer in 2021; set DSA and competitive programming problems for HackerEarth; led a team of more than 100 contributors as Technical Content Lead at Unstop; taught Java, DSA and web development as a Subject Matter Expert with upGrad; and managed content for InterviewBit and Scaler Topics as a Product Manager at Scaler. Before Parikshaa AI, he founded ByteSkill, an EdTech venture that partnered with more than ten colleges.</p>
<p>He has mentored more than 10,000 students, run workshops in over 200 colleges, and written more than 500 DSA problems. Students he mentors have reached the Grand Finale of the Meta AI Hackathon, qualified for Google Summer of Code, and competed in ACM ICPC. In 2026 he was ranked #44 in Topmate&rsquo;s Top 100 Creators of the Year and featured on a billboard in Times Square, New York.</p>
<p>Deepak is from Varanasi, Uttar Pradesh. He left home to study engineering at Lovely Professional University in Phagwara, Punjab, where he earned a B.Tech (Honours) in Computer Science and Engineering in 2019, and later completed an MS in Machine Learning at the Georgia Institute of Technology.</p>
<p>In 2020 he received an SDE internship offer from ShareChat that was withdrawn during the COVID-19 pandemic, the story that opens this book.</p>
<div class="connect">
<div class="connect-h">Stay in touch</div>
<table>
<tr><td>LinkedIn</td><td>linkedin.com/in/deepakvish001</td></tr>
<tr><td>One-on-one mentoring</td><td>topmate.io/deepakvish001</td></tr>
<tr><td>Parikshaa AI</td><td>www.parikshaa.org</td></tr>
</table>
<p class="small">If this book helped you crack an interview, I would love to hear about it. Send me a message on LinkedIn with the company name and what worked.</p>
</div>
</section>
"""

# ------------------------------------------------------------------ CSS
FONTS = S + "/fonts/package/files"
CSS = f"""
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-400-normal.woff2'); font-weight: 400; font-style: normal; }}
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-400-italic.woff2'); font-weight: 400; font-style: italic; }}
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-500-normal.woff2'); font-weight: 500; font-style: normal; }}
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-500-italic.woff2'); font-weight: 500; font-style: italic; }}
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-600-normal.woff2'); font-weight: 600; font-style: normal; }}
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-600-italic.woff2'); font-weight: 600; font-style: italic; }}
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-700-normal.woff2'); font-weight: 700; font-style: normal; }}
@font-face {{ font-family: 'LIT'; src: url('{S}/fonts/ns/package/files/noto-sans-latin-700-italic.woff2'); font-weight: 700; font-style: italic; }}

@page {{
  size: 6in 9in;
  margin: 0.78in 0.6in 0.8in 0.8in;
  @top-center {{ content: string(chapter, first-except); font: italic 500 9pt 'LIT'; color: #000; }}
  @bottom-center {{ content: none; }}
}}
@page :left {{
  margin: 0.78in 0.8in 0.8in 0.6in;
  @top-center {{ content: string(chapter, first-except); font: italic 500 9pt 'LIT'; color: #000; }}
}}
@page :blank {{ @top-center {{ content: none }} @bottom-center {{ content: none }} }}

html {{ font-family: 'LIT', serif; font-weight: 500; font-size: 10.5pt; line-height: 1.55; color: #000;
       hyphens: auto; hyphenate-character: "-"; hyphenate-limit-chars: 6 3 3; font-variant-ligatures: common-ligatures; }}
body {{ string-set: booktitle "{TITLE}"; }}
p {{ margin: 0 0 0.8em; text-align: justify; text-indent: 0; orphans: 2; widows: 2; string-set: booktitle "{TITLE}"; }}
strong {{ font-weight: 700; }}
em {{ font-style: italic; }}
code {{ font-family: 'JetBrains Mono', monospace; font-weight: 500; font-size: 0.84em; hyphens: none; font-variant-ligatures: none; font-feature-settings: 'calt' 0, 'liga' 0; background: #eeeeee; padding: 0 0.2em; border-radius: 2pt; }}
a {{ color: inherit; text-decoration: none; }}

/* every Part and Chapter starts on a new page */
section.part {{ break-before: page; padding-top: 0.45in; text-align: left; string-set: chapter "", booktitle ""; }}
.part-label {{ font: italic 700 9pt 'LIT'; letter-spacing: 0.2em; text-transform: uppercase; }}
h1.part-title {{ font: italic 700 15pt/1.25 'LIT'; margin: 0.05in 0 0; bookmark-level: 1; }}
section.chapter {{ break-before: page; padding-top: 0.45in; margin-bottom: 0.3in; break-after: avoid; }}
section.part + section.chapter {{ break-before: avoid; padding-top: 0.35in; }}
.chap-label {{ font: italic 700 9pt 'LIT'; letter-spacing: 0.2em; text-transform: uppercase; }}
h1.chap-title {{ font: italic 700 20pt/1.2 'LIT'; margin: 0.08in 0 0; string-set: chapter content(), booktitle ""; bookmark-level: 2; }}
p.inthis {{ font-style: italic; font-size: 10pt; text-align: left; margin: -0.15in 0 0.25in; }}
.inthis-h {{ font-style: normal; font-weight: 700; margin-right: 0.4em; }}

h2 {{ font: italic 700 13pt/1.3 'LIT'; margin: 1.3em 0 0.5em; break-after: avoid; bookmark-level: 3; }}
h3 {{ font: italic 700 11.5pt/1.35 'LIT'; margin: 1.1em 0 0.4em; break-after: avoid; bookmark-level: none; }}
h4 {{ font: italic 700 10.8pt/1.4 'LIT'; margin: 1em 0 0.4em; break-after: avoid; bookmark-level: none; }}
h4 code {{ font-style: normal; }}
p.runin {{ font-style: italic; margin: 1em 0 0.4em; break-after: avoid; text-align: left; }}
p.problem-statement {{ background: #eeeeee; padding: 0.06in 0.14in; margin: 0; text-align: justify; }}
:not(.problem-statement) + p.problem-statement {{ padding-top: 0.12in; }}
p.problem-statement + :not(.problem-statement) {{ margin-top: 0.2in; }}

ul, ol {{ margin: 0 0 0.8em; padding-left: 1.35em; }}
ul ul, ol ol, ul ol, ol ul {{ margin: 0.25em 0 0.25em; padding-left: 1.25em; }}
li {{ margin: 0 0 0.3em; text-align: justify; orphans: 1; widows: 1; }}
ul.d1 {{ list-style-type: "\\2022\\00a0\\00a0"; }}
ul.d2 {{ list-style-type: "\\2013\\00a0\\00a0"; }}
ul.d3 {{ list-style-type: "\\00b7\\00a0\\00a0"; }}
p.li-p {{ margin: 0.3em 0 0.3em 1.35em; }}
li p.li-p {{ margin-left: 0; }}

pre.code {{ font-family: 'JetBrains Mono', monospace; font-weight: 500; font-variant-ligatures: none; font-feature-settings: 'calt' 0, 'liga' 0;
           font-size: 8pt; line-height: 1.5; background: #f0f0f0; color: #000;
           padding: 0.6em 0.75em; margin: 0 0 0.9em; white-space: pre-wrap; orphans: 3; widows: 3; hyphens: none; text-align: left; }}
pre.code.wide {{ font-size: 7.1pt; }}
pre.code.wider {{ font-size: 6.3pt; }}
pre.code code {{ font-size: 1em; background: none; padding: 0; }}
pre.code span {{ color: #000; }}
pre.code .k, pre.code .kn, pre.code .kd, pre.code .kc, pre.code .kr, pre.code .ow {{ font-weight: 700; }}
pre.code .c, pre.code .c1, pre.code .cm, pre.code .ch {{ font-style: italic; }}

.note {{ background: #eeeeee; padding: 0.6em 0.8em 0.1em; margin: 0 0 0.9em; font-size: 10.2pt; }}
.note p {{ text-align: justify; margin-bottom: 0.5em; }}
.note-label {{ font-weight: 700; margin-right: 0.35em; }}
figure {{ margin: 0.2em 0 0.9em; text-align: center; break-inside: avoid; }}
figure img {{ max-width: 100%; max-height: 2.2in; }}
figure img + img {{ margin-left: 1.5%; }}
.res-title {{ font-weight: 700; }}
.url {{ font-family: 'JetBrains Mono', monospace; font-size: 7.8pt; word-break: break-all; hyphens: none; }}
p.credit {{ font-style: italic; font-size: 9pt; text-align: left; margin: 0.4em 0 1em; }}
table.tbl {{ width: 100%; border-collapse: collapse; margin: 0.2em 0 1em; font-size: 9.2pt; line-height: 1.35; break-inside: avoid; }}
table.tbl th {{ text-align: left; font-style: italic; font-weight: 700; background: #e2e2e2; padding: 4pt 6pt; }}
table.tbl td {{ padding: 4pt 6pt; vertical-align: top; text-align: left; }}
table.tbl tbody tr:nth-child(even) td {{ background: #f1f1f1; }}
sup {{ font-size: 0.7em; line-height: 0; }}
.appx-lang {{ font-style: italic; font-weight: 700; margin: 0.6em 0 0.3em; }}
.eq {{ font-weight: 700; }}

section.backmatter {{ break-before: page; padding-top: 0.45in; }}
h1.bm-title {{ font: italic 700 20pt/1.2 'LIT'; margin: 0 0 0.3in; string-set: chapter content(), booktitle ""; bookmark-level: 1; }}
.signoff {{ text-align: right; font-style: italic; margin-top: 1em; }}
p.lead {{ font-size: 11pt; }}
.connect {{ margin-top: 1.2em; break-inside: avoid; }}
.connect-h {{ font-style: italic; font-weight: 700; font-size: 9pt; letter-spacing: 0.18em; text-transform: uppercase; margin-bottom: 0.4em; }}
.connect table {{ border-collapse: collapse; font-size: 10.5pt; margin-bottom: 0.6em; }}
.connect td {{ padding: 0.12em 1.2em 0.12em 0; border: none; }}
.connect td:first-child {{ font-style: italic; }}
.small {{ font-size: 10pt; }}
"""
main_html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title><style>{CSS}</style></head>
<body>{body_html}{back}</body></html>"""
open(B + "/main.html", "w").write(main_html)

print("rendering main...")
main_doc = weasyprint.HTML(string=main_html, base_url=B).render()
anchors = {}
for i, p in enumerate(main_doc.pages):
    for a in p.anchors:
        anchors.setdefault(a, i)
main_doc.write_pdf(B + "/main.pdf")
print("main pages", len(main_doc.pages))
json.dump({"anchors": anchors, "parts": parts_seen}, open(B + "/struct.json", "w"))
