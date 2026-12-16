"""Build the launch-ready book PDF from blocks.json."""
import json, re, html, os, io
from pygments import highlight
from pygments.lexers import PythonLexer, JavascriptLexer, JavaLexer, TextLexer
from pygments.formatters import HtmlFormatter
import weasyprint
import pymupdf as fitz

S = "/tmp/claude-0/s/170451635683/scratchpad"
B = S + "/build"
blocks = json.load(open(B + "/blocks.json"))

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
    (r"the \"How To Solve Problems\" steps", "the four steps from Chapter 4"),
    (r"mentioned in the \"How To Solve Problems\" section", "described in Chapters 4 and 5"),
    (r"\"How To Solve Problems\.\"", "Chapters 4 and 5."),
    (r"as outlined in The Algorithm Practice Process,", "as outlined in Chapter 6,"),
    (r"following the steps in the Algorithm Practice Process section", "following the steps in Chapter 6"),
    (r"Follow the advice given in The System Design Interview section\.", "Follow the advice given in Part IV."),
    (r"with the provided course examples", "with the worked examples in Part III"),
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

def edit(h):
    for a, b in EDITS:
        h = re.sub(a, b, h, flags=re.S)
    return h

# ------------------------------------------------------------------ structure
PARTS = {
    "__start__": ("I", "Foundations", "How learning works, what a tech interview really looks like, and the vocabulary you need before you solve a single problem."),
    "Mastering Problem-Solving: Basics": ("II", "The Problem-Solving Method", "A four-step system for any algorithm question, and a practice blueprint that makes the system stick."),
    "Two Sum": ("III", "Worked Problems", "Seven problems solved slowly and in full, including the wrong turns. Try each one yourself before you read on."),
    "Approaching System Design Interviews": ("IV", "System Design Interviews", "How to approach open-ended design questions, the concepts you will lean on, and how to run the conversation."),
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

def norm(t):
    return re.sub(r"\s+", " ", t.replace("\xa0", " ")).strip()

# ------------------------------------------------------------------ code
fmt = HtmlFormatter(nowrap=True)
def code_html(lines):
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
    wide = max(len(l) for l in lines) > 78
    return f'<pre class="code{" wide" if wide else ""}"><code>{highlight(src, lx, fmt).rstrip()}</code></pre>'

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
def new_chapter(title, part=None):
    global chap_no
    close_lists(); close_quote()
    if part:
        pid = f"part-{part[0]}"
        out.append(f'<section class="part" id="{pid}"><div class="part-label">Part {part[0]}</div>'
                   f'<h1 class="part-title">{html.escape(part[1])}</h1><div class="orn"></div><p class="part-blurb">{html.escape(part[2])}</p><!--INPART:{pid}--></section>')
        parts_seen.append({"num": part[0], "title": part[1], "id": pid, "chapters": []})
    chap_no += 1
    cid = f"ch-{chap_no}"
    out.append(f'<section class="chapter" id="{cid}"><div class="chap-label">Chapter {chap_no}</div>'
               f'<h1 class="chap-title">{html.escape(title)}</h1><div class="orn"></div><!--INCH:{cid}--></section>')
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
    if first:
        new_chapter("Introduction", PARTS["__start__"])
        first = False
    if k in ("h1", "h2", "h3"):
        t = norm(b["text"])
        if t in CHAPTERS:
            title = CHAPTERS[t] or t
            new_chapter(title, PARTS.get(t))
            state["problem"] = t in PROBLEMS
            state["fresh"] = t in PROBLEMS
            if t in KEEP_AS_SECTION:
                heading(2, t)
            continue
        if state["problem"]:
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
        pct = min(100, round(b["w"] / 468 * 100))
        if b["h"] / b["w"] > 1.15:
            out.append(f'<figure><img src="{B}/{b["src"]}" style="height:3.5in"></figure>')
        else:
            out.append(f'<figure><img src="{B}/{b["src"]}" style="width:{pct}%"></figure>')
        continue
    if k == "li":
        emit_li(b)
        continue
    if k == "p":
        h = edit(b["html"])
        if h.startswith("Congratulations on completing this comprehensive guide"):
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
        items = "".join(f'<li><span class="pc">Chapter {c["num"]}</span>{html.escape(c["title"])}</li>' for c in p["chapters"])
        h = h.replace(f"<!--INPART:{p['id']}-->", f'<ul class="inpart">{items}</ul>')
        for c in p["chapters"]:
            if p["num"] == "III":
                box = ('<div class="inthis"><div class="inthis-h">How this chapter works</div>'
                       '<p>1. Understand the problem &nbsp;·&nbsp; 2. Come up with a solution &nbsp;·&nbsp; 3. Write the solution &nbsp;·&nbsp; 4. Test and reflect</p></div>')
            elif len(c["sections"]) >= 2:
                lis = "".join(f'<li>{html.escape(html.unescape(x["title"]).rstrip(":"))}</li>' for x in c["sections"])
                box = f'<div class="inthis"><div class="inthis-h">In this chapter</div><ul>{lis}</ul></div>'
            else:
                box = ""
            h = h.replace(f"<!--INCH:{c['id']}-->", box)
    return h

body_html = polish(fill_placeholders(body_html))
# ------------------------------------------------------------------ back matter
SIGNOFF = '<p class="signoff">Deepak Vishwakarma<br>Varanasi, December 2026</p>'
back = f"""
<section class="backmatter" id="closing"><h1 class="bm-title">Closing Words</h1>
{''.join(f'<p>{c}</p>' for c in closing)}
{SIGNOFF}
</section>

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
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-400-normal.woff2'); font-weight: 400; font-style: normal; }}
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-400-italic.woff2'); font-weight: 400; font-style: italic; }}
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-500-normal.woff2'); font-weight: 500; font-style: normal; }}
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-500-italic.woff2'); font-weight: 500; font-style: italic; }}
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-600-normal.woff2'); font-weight: 600; font-style: normal; }}
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-600-italic.woff2'); font-weight: 600; font-style: italic; }}
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-700-normal.woff2'); font-weight: 700; font-style: normal; }}
@font-face {{ font-family: 'EBG'; src: url('{S}/fonts/ebg/files/eb-garamond-latin-700-italic.woff2'); font-weight: 700; font-style: italic; }}

:root {{ --ink: #161616; --accent: #7b2d26; --muted: #5d5850; --rule: #b9b2a5; --shade: #f4f2ee; }}
@page {{
  size: 6in 9in;
  margin: 0.78in 0.62in 0.8in 0.82in;
  @top-center {{ content: string(chapter, first-except); font: italic 400 9.5pt 'EBG'; color: #333; }}
  @bottom-center {{ content: counter(page); font: 400 10pt 'EBG'; color: #222; }}
}}
@page :left {{
  margin: 0.78in 0.82in 0.8in 0.62in;
  @top-center {{ content: string(booktitle); font: 400 8pt 'EBG'; letter-spacing: 0.16em; text-transform: uppercase; color: #333; }}
}}
@page :blank {{ @top-center {{ content: none }} @bottom-center {{ content: none }} }}
@page opener {{ @top-center {{ content: none }} @bottom-center {{ content: none }} }}

html {{ font-family: 'EBG', serif; font-size: 11.6pt; line-height: 1.38; color: var(--ink);
       hyphens: auto; hyphenate-character: "-"; hyphenate-limit-chars: 6 3 3; font-variant-ligatures: common-ligatures; }}
body {{ string-set: booktitle "{TITLE}"; }}
p {{ margin: 0; text-align: justify; orphans: 2; widows: 2; }}
p + p {{ text-indent: 1.3em; }}
strong {{ font-weight: 600; }}
code {{ font-family: 'JetBrains Mono', monospace; font-size: 0.72em; hyphens: none; }}
a {{ color: inherit; text-decoration: none; }}

/* parts */
section.part {{ page: opener; break-before: right; break-after: page; padding-top: 1.55in; text-align: center; string-set: chapter ""; }}
.part-label {{ font: 400 10pt 'EBG'; letter-spacing: 0.32em; text-transform: uppercase; color: var(--accent); }}
h1.part-title {{ font: 500 26pt/1.15 'EBG'; margin: 0.14in 0 0; bookmark-level: 1; }}
.orn {{ width: 0.9in; height: 0; border-top: 0.6pt solid var(--ink); margin: 0.2in auto 0.2in; }}
.part-blurb {{ font-style: italic; font-size: 11.5pt; color: var(--muted); max-width: 3.6in; margin: 0 auto; text-align: center; }}
ul.inpart {{ list-style: none; padding: 0; margin: 0.45in auto 0; max-width: 3.4in; text-align: left; font-size: 10.8pt; }}
ul.inpart li {{ padding: 0.06in 0; border-bottom: 0.4pt solid #d8d2c6; }}
ul.inpart .pc {{ display: inline-block; width: 0.95in; font-size: 8.2pt; letter-spacing: 0.14em; text-transform: uppercase; color: var(--accent); }}

/* chapters */
section.chapter {{ break-before: page; padding-top: 0.75in; margin-bottom: 0.3in; text-align: center; }}
.chap-label {{ font: 400 9.5pt 'EBG'; letter-spacing: 0.32em; text-transform: uppercase; color: var(--accent); }}
h1.chap-title {{ font: 500 21pt/1.2 'EBG'; margin: 0.1in 0.2in 0; string-set: chapter content(); bookmark-level: 2; }}
.inthis {{ text-align: left; margin: 0.05in 0.15in 0; padding: 0.09in 0.14in; background: var(--shade); font-size: 10pt; line-height: 1.35; }}
.inthis-h {{ font: 600 7.6pt 'EBG'; letter-spacing: 0.2em; text-transform: uppercase; color: var(--accent); margin-bottom: 0.04in; }}
.inthis ul {{ margin: 0; padding-left: 1.1em; columns: 1; }}
.inthis li {{ margin: 0.02em 0; }}
.inthis p {{ text-align: left; font-style: italic; }}

h2 {{ font: 600 13.2pt/1.25 'EBG'; margin: 1.25em 0 0.45em; break-after: avoid; bookmark-level: 3; }}
h3 {{ font: italic 600 11.8pt/1.3 'EBG'; margin: 1em 0 0.3em; break-after: avoid; bookmark-level: none; }}
h4 {{ font: italic 500 11.4pt/1.35 'EBG'; margin: 0.9em 0 0.3em; break-after: avoid; bookmark-level: none; color: #222; }}
h4 code {{ font-style: normal; }}
p.runin {{ margin-top: 0.7em; break-after: avoid; text-align: left; text-indent: 0; }}
p.problem-statement {{ background: #ece7dc; border-left: 2.2pt solid var(--accent); padding: 0.03in 0.14in; margin: 0; text-indent: 0 !important; text-align: left; }}
:not(.problem-statement) + p.problem-statement {{ margin-top: 0.12in; padding-top: 0.1in; }}
p.problem-statement + :not(.problem-statement) {{ margin-top: 0.14in; }}
p.problem-statement + pre.code {{ margin-top: 0.06in; }}
h2 + p, h3 + p, h4 + p {{ text-indent: 0; }}

ul, ol {{ margin: 0.35em 0 0.55em; padding-left: 1.4em; }}
ul ul, ol ol, ul ol, ol ul {{ margin: 0.15em 0 0.2em; padding-left: 1.25em; }}
li {{ margin: 0 0 0.18em; text-align: left; }}
ul.d1 {{ list-style-type: "\\2022\\00a0\\00a0"; }}
ul.d2 {{ list-style-type: "\\2013\\00a0\\00a0"; }}
ul.d3 {{ list-style-type: "\\00b7\\00a0\\00a0"; }}
p.li-p {{ margin: 0.15em 0 0.3em 1.4em; text-indent: 0; }}
li p.li-p {{ margin-left: 0; }}

pre.code {{ font-family: 'JetBrains Mono', monospace; font-size: 7.3pt; line-height: 1.5; background: var(--shade);
           padding: 0.5em 0.7em; margin: 0.5em 0 0.7em; white-space: pre-wrap; break-inside: avoid; hyphens: none; text-align: left; }}
pre.code.wide {{ font-size: 6.5pt; }}
pre.code code {{ font-size: 1em; color: #1e1e1e; }}
.k, .kn, .kd, .kc, .kr, .ow {{ font-weight: 700; color: #000; }}
.c, .c1, .cm, .ch {{ color: #6f6a62; font-style: italic; }}
.s, .s1, .s2, .sa, .sd {{ color: #3f5f1f; }}
.mi, .mf, .m {{ color: #6b2f74; }}

.note {{ border-top: 0.6pt solid var(--ink); border-bottom: 0.6pt solid var(--ink); padding: 0.45em 0.2em; margin: 0.7em 0 0.8em; font-size: 10.5pt; break-inside: avoid; }}
.note p {{ text-align: left; }}
.note p + p {{ text-indent: 0; margin-top: 0.3em; }}
.note-label {{ font: 600 7.8pt 'EBG'; letter-spacing: 0.2em; text-transform: uppercase; color: var(--accent); margin-right: 0.35em; }}
figure {{ margin: 0.6em 0 0.8em; text-align: center; break-inside: avoid; }}
figure img {{ max-width: 100%; }}
.res-title {{ font-weight: 600; }}
.eq {{ font-size: 8.5pt; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); }}
figure + p, pre + p, ul + p, ol + p, div + p {{ text-indent: 0; }}

section.backmatter {{ break-before: page; }}
h1.bm-title {{ font: 500 21pt/1.2 'EBG'; text-align: center; margin: 0.75in 0 0.4in; string-set: chapter content(); bookmark-level: 1; }}
.signoff {{ break-before: avoid; text-align: right; font-style: italic; margin-top: 1em; text-indent: 0; }}
p.lead {{ font-size: 11.6pt; }}
.connect {{ margin-top: 1.2em; border-top: 0.6pt solid var(--ink); padding-top: 0.7em; break-inside: avoid; }}
.connect-h {{ font: 600 8pt 'EBG'; letter-spacing: 0.22em; text-transform: uppercase; color: var(--accent); margin-bottom: 0.4em; }}
.connect table {{ border-collapse: collapse; font-size: 10.5pt; margin-bottom: 0.7em; }}
.connect td {{ padding: 0.15em 1.2em 0.15em 0; }}
.connect td:first-child {{ color: var(--muted); font-style: italic; }}
.small {{ font-size: 10pt; color: #333; }}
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
