"""Front matter, cover, contents with page numbers, merge, links, outline, metadata."""
import json, re, html, os
import weasyprint
import pymupdf as fitz

S = "/tmp/claude-0/s/170451635683/scratchpad"
B = S + "/build"
OUTDIR = "/home/user/YT-script/book"
os.makedirs(OUTDIR, exist_ok=True)
st = json.load(open(B + "/struct.json"))
anchors, parts = st["anchors"], st["parts"]
main_css = re.search(r"<style>(.*)</style>", open(B + "/main.html").read(), re.S).group(1)
TITLE, SUB, AUTHOR = "Decode Your Coding Interview", "Master the Skills, Land Your Dream Job", "Deepak Vishwakarma"

def roman(n):
    vals = [(10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    r = ""
    for v, s in vals:
        while n >= v:
            r += s; n -= v
    return r

FRONT_CSS = main_css + """
@page front { @top-center { content: none; } @bottom-center { content: counter(page, lower-roman); font: 400 10pt 'EBG'; } }
@page plain { @top-center { content: none; } @bottom-center { content: none; } }
body { string-set: booktitle ""; }
.plain { page: plain; }
.front { page: front; }
.halftitle { break-after: page; padding-top: 2.4in; text-align: center; }
.halftitle h1 { font: 500 19pt 'EBG'; letter-spacing: 0.02em; margin: 0; bookmark-level: none; }
.blank { break-after: page; height: 1px; }
.titlepage { break-before: right; break-after: page; padding-top: 1.2in; height: 6.1in; position: relative; text-align: center; }
.titlepage .t { font: 500 30pt/1.12 'EBG'; margin: 0; }
.titlepage .rule { width: 0.9in; border-top: 0.6pt solid var(--ink); margin: 0.28in auto 0.22in; }
.titlepage .s { font-style: italic; font-size: 14pt; color: #333; }
.titlepage .a { position: absolute; bottom: 0.9in; left: 0; right: 0; text-align: center; }
.titlepage .a .n { font: 500 14pt 'EBG'; letter-spacing: 0.22em; text-transform: uppercase; }
.titlepage .a .r { font: italic 400 10.5pt 'EBG'; color: var(--muted); margin-top: 0.06in; }
.titlepage .pub { position: absolute; bottom: 0.25in; left: 0; right: 0; text-align: center; font: 400 8.5pt 'EBG'; letter-spacing: 0.24em; text-transform: uppercase; color: var(--muted); }
.copyright { break-after: page; padding-top: 3.1in; font-size: 8.8pt; line-height: 1.42; color: #222; }
.copyright p { text-align: left; margin: 0 0 0.65em; text-indent: 0 !important; }
.copyright .ct { font-weight: 600; font-size: 9.5pt; margin-bottom: 0.15em; }
.dedication { break-before: right; break-after: page; padding-top: 2.4in; text-align: center; font-style: italic; font-size: 12.5pt; line-height: 1.6; }
.dedication p { text-align: center; text-indent: 0 !important; margin-bottom: 0.8em; }
.toc { break-before: right; }
.toc h1, .fm h1 { font: 500 21pt/1.2 'EBG'; text-align: center; margin: 0.75in 0 0.35in; bookmark-level: none; }
.toc .p { font: 500 8.6pt 'EBG'; letter-spacing: 0.24em; text-transform: uppercase; color: var(--accent); margin: 0.9em 0 0.25em; break-after: avoid; }
.toc .row { margin: 0.02em 0; text-align: left; line-height: 1.34; text-indent: 0 !important; }
.toc .row::after { content: leader(". ") attr(data-p); font: 400 10pt 'EBG'; color: #222; }
.toc .ch { font: 500 11pt 'EBG'; margin-top: 0.22em; break-after: avoid; }
.toc .ch .num { display: inline-block; width: 1.7em; color: var(--accent); }
.toc .sec { font: italic 400 9.8pt 'EBG'; color: #333; padding-left: 1.7em; }
.toc .fmrow { font: 400 11pt 'EBG'; }
.fm { break-before: right; }
.fm h1 { string-set: none; }
.fm p { text-align: justify; }
.fm .leadin { font-weight: 500; letter-spacing: 0.12em; text-transform: uppercase; font-size: 10pt; }
.fm .sig { text-align: right; font-style: italic; margin-top: 1.2em; text-indent: 0 !important; }
.fm dl { margin: 0.5em 0 0.9em; }
.fm dt { font-weight: 600; margin-top: 0.55em; }
.fm dd { margin: 0.05em 0 0 1.2em; }
.fm dl + p { text-indent: 0; }
"""

def link(id_):
    return f"https://goto.local/{id_}"

def toc_html(fpages):
    r = ['<section class="toc front" id="contents"><h1>Contents</h1>']
    for key, lbl in (("preface", "Preface: The Offer That Never Began"), ("howto", "How to Use This Book")):
        r.append(f'<div class="row fmrow" data-p="{fpages.get(key, "x")}"><a href="{link(key)}">{lbl}</a></div>')
    for p in parts:
        r.append(f'<div class="p"><a href="{link(p["id"])}">Part {p["num"]} &nbsp;·&nbsp; {html.escape(p["title"])}</a></div>')
        for c in p["chapters"]:
            r.append(f'<div class="row ch" data-p="{anchors[c["id"]] + 1}"><a href="{link(c["id"])}"><span class="num">{c["num"]}</span>{html.escape(c["title"])}</a></div>')
            if p["num"] != "III":
                for s_ in c["sections"]:
                    t = s_["title"].replace("“", '"').replace("”", '"')
                    t = html.escape(re.sub(r":$", "", html.unescape(t)))
                    r.append(f'<div class="row sec" data-p="{anchors[s_["id"]] + 1}"><a href="{link(s_["id"])}">{t}</a></div>')
    r.append('<div class="p">Back Matter</div>')
    for key, lbl in (("closing", "Closing Words"), ("ack", "Acknowledgements"), ("author", "About the Author")):
        r.append(f'<div class="row fmrow" data-p="{anchors[key] + 1}"><a href="{link(key)}">{lbl}</a></div>')
    r.append("</section>")
    return "\n".join(r)

PREFACE = """
<section class="fm front" id="preface"><h1>Preface: The Offer That Never Began</h1>
<p class="open"><span class="leadin">On 16 April 2020,</span> I received an offer letter from ShareChat for a six-month Software Development Engineer internship in Bengaluru, starting on 1 June. I had grown up in Varanasi, travelled more than a thousand kilometres to Punjab to study Computer Science at Lovely Professional University, graduated the year before, and had just finished the Scaler fellowship. For a boy from Varanasi, a letter like that from one of India&rsquo;s fastest-growing startups felt like a door finally opening.</p>
<p>The country had gone into a nationwide lockdown three weeks earlier. Like everyone else, I assumed it would be over in a month or two. I read the letter many times. I started planning the move to Bengaluru.</p>
<p>Before June arrived, a second letter came. Because of &ldquo;certain unavoidable circumstances,&rdquo; it said, the company was required to retract the offer. It was a kind letter. It said they hoped to work with me in the future and wished me the very best. It was also final.</p>
<p>That was not the only door that closed that spring. At the same time I was partway through interview processes with Google, Microsoft and Amazon for international roles. Rounds I had prepared for over many months simply stopped in the middle. Some were put on hold, some went quiet, and none of them reached the end. Nobody had done anything wrong. The world had hit pause, and hiring paused with it.</p>
<p>I won&rsquo;t pretend that was easy. But a few weeks into that silence I noticed something. The letters could be taken back. What I had learned while preparing for those interviews could not. The habit of slowing down to understand a problem, the instinct to start with a small example, the discipline of testing my own code before anyone else did: all of that was still mine. So I kept doing the one thing nobody could cancel. I kept solving problems, and I started helping other people solve them.</p>
<p>That year I was teaching Java and data structures with upGrad, setting problems for HackerEarth and writing for GeeksforGeeks. Over the next few years that grew into leading technical content at Unstop, managing content for InterviewBit and Scaler, founding ByteSkill, and today building Parikshaa AI, an assessment platform used by engineering colleges for coding tests and placements. Along the way I have mentored more than ten thousand students and written more than five hundred DSA problems. I have now sat on every side of the table: the candidate who was waiting, the teacher in the classroom, the person writing the questions, and the founder building the tools that run the tests.</p>
<p>Across all of it, I kept seeing the same pattern. The students who struggle are rarely the ones who know the least. They are the ones who have memorised solutions without a method for finding new ones. Put them in front of an unfamiliar question with an interviewer watching, and the memorised answers vanish.</p>
<p>This book is my attempt to give you the method. It is built on what research tells us about how people actually learn, on a four-step approach to problem-solving that has been around since George P&oacute;lya wrote <em>How to Solve It</em> in 1945, and on seven problems worked through slowly, wrong turns included, so you can watch the method operate.</p>
<p>Offer letters can be withdrawn and hiring can freeze overnight. The way you think stays with you. Build that, and you can walk into any interview room, in any year, and do your best work.</p>
<p class="sig">Deepak Vishwakarma<br>Varanasi, Uttar Pradesh</p>
</section>
"""

HOWTO = """
<section class="fm front" id="howto"><h1>How to Use This Book</h1>
<p>The book is organised in five parts. You can read it front to back, but each part also stands on its own.</p>
<dl>
<dt>Part I &middot; Foundations</dt><dd>How learning works, what a tech interview looks like from the first recruiter call to the onsite rounds, and the vocabulary of data structures and algorithms you need to own.</dd>
<dt>Part II &middot; The Problem-Solving Method</dt><dd>The four steps: understand the problem, devise a plan, carry it out, and look back. Then a practice blueprint that uses spaced repetition and reflection so the method sticks.</dd>
<dt>Part III &middot; Worked Problems</dt><dd>Seven problems solved in full, from Two Sum to Jump Game. Each one follows the same four steps, and each one shows the dead ends as well as the final answer.</dd>
<dt>Part IV &middot; System Design Interviews</dt><dd>How to approach open-ended design questions and keep the conversation structured.</dd>
<dt>Part V &middot; Practice, Plans and Resources</dt><dd>A checklist, a sample weekly schedule, curated question lists and further reading.</dd>
</dl>
<p><strong>A few suggestions.</strong> Don&rsquo;t try to read this in one sitting. In Part III, stop when you reach a problem statement and attempt it yourself for twenty to thirty minutes before reading on; you will learn far more from your own wrong turns than from mine. Most code is in Python because it reads almost like pseudocode, but practise in the language you will use in the interview. Come back to each worked problem a week later and solve it again from a blank page. And keep a notebook of every mistake you make, because that notebook will become the most valuable book you own.</p>
<p><strong>Conventions.</strong> Code and identifiers appear in <code>monospace</code>. Shaded boxes marked <span class="note-label">Note</span> contain tips and warnings worth pausing on.</p>
</section>
"""

def front_html(fpages):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{FRONT_CSS}</style></head><body>
<section class="halftitle plain"><h1>{TITLE}</h1></section>
<div class="blank plain"></div>
<section class="titlepage plain">
  <div class="t">Decode Your<br>Coding Interview</div>
  <div class="rule"></div>
  <div class="s">{SUB}</div>
  <div class="a"><div class="n">{AUTHOR}</div><div class="r">Founder, Parikshaa AI</div></div>
  <div class="pub">Varanasi &nbsp;·&nbsp; India</div>
</section>
<section class="copyright plain">
<p class="ct">{TITLE}: {SUB}</p>
<p>Copyright &copy; 2026 Deepak Vishwakarma. All rights reserved.</p>
<p>No part of this book may be reproduced, stored in a retrieval system, or transmitted in any form or by any means, electronic, mechanical, photocopying, recording or otherwise, without the prior written permission of the author, except for brief quotations in reviews and articles.</p>
<p>The information in this book is provided in good faith and without warranty. Interview formats differ between companies and change over time; the author is not responsible for outcomes arising from the use of this material. Code samples may be used freely for personal practice.</p>
<p>Company and product names mentioned in this book, including Google, Microsoft, Amazon, ShareChat, LeetCode, HackerRank and others, are trademarks of their respective owners. They are used for identification only and do not imply any affiliation or endorsement.</p>
<p>First edition, December 2026<br>Published by the author, Varanasi, Uttar Pradesh, India<br>www.parikshaa.org</p>
<p>Set in EB Garamond and JetBrains Mono.</p>
</section>
<section class="dedication plain"><p>For every student who opened an offer letter,<br>and a few weeks later, a letter taking it back.</p><p>The skills stay with you.</p></section>
<div class="blank plain"></div>
{toc_html(fpages)}
{PREFACE}
{HOWTO}
</body></html>"""

# ---------------- cover
G = S + "/fonts/ebg/files"
COVER_CSS = """
@font-face { font-family: 'EBG'; src: url('%(G)s/eb-garamond-latin-400-normal.woff2'); font-weight: 400; font-style: normal; }
@font-face { font-family: 'EBG'; src: url('%(G)s/eb-garamond-latin-400-italic.woff2'); font-weight: 400; font-style: italic; }
@font-face { font-family: 'EBG'; src: url('%(G)s/eb-garamond-latin-600-normal.woff2'); font-weight: 600; font-style: normal; }
@font-face { font-family: 'EBG'; src: url('%(G)s/eb-garamond-latin-700-normal.woff2'); font-weight: 700; font-style: normal; }
@page { size: 6in 9in; margin: 0; }
html, body { margin: 0; }
.cv { width: 6in; height: 9in; background: #1c1a4a; color: #fbf4e6; position: relative; overflow: hidden; break-after: page; font-family: 'EBG'; }
.stripe { position: absolute; left: -0.125in; right: -0.125in; top: -0.125in; height: 0.3in; }
.stripe span { float: left; height: 100%%; width: 25%%; }
.c1 { background: #f2a33a; } .c2 { background: #d63a7a; } .c3 { background: #18a39b; } .c4 { background: #3f8fdc; }
.lab { position: absolute; left: 0.6in; top: 0.58in; font: 600 8pt 'EBG'; letter-spacing: 0.3em; text-transform: uppercase; color: #ffc845; }
.tiles { position: absolute; left: 0.6in; top: 1.15in; }
.tile { position: absolute; top: 0; width: 0.68in; height: 0.68in; border-radius: 4pt; font: 700 17pt/0.68in 'JetBrains Mono'; text-align: center; color: #fff; }
.idx { position: absolute; top: -0.22in; width: 0.68in; text-align: center; font: 400 7pt 'JetBrains Mono'; color: #a9a6d6; }
.hl { box-shadow: 0 0 0 2.5pt #ffc845; }
.arc { position: absolute; top: 0.62in; left: 0.34in; width: 0.78in; height: 0.36in; border: 2pt solid #ffc845; border-top: none; border-radius: 0 0 0.4in 0.4in; }
.tgt { position: absolute; top: 1.02in; left: 0.2in; white-space: nowrap; font: 400 9pt 'JetBrains Mono'; color: #ffc845; }
.t { position: absolute; left: 0.58in; right: 0.4in; top: 3.05in; font: 600 46pt/1.0 'EBG'; color: #fbf4e6; }
.t .d { color: #ffc845; }
.rule { position: absolute; left: 0.62in; top: 5.15in; width: 1.1in; height: 3pt; background: #d63a7a; }
.s { position: absolute; left: 0.62in; right: 0.5in; top: 5.35in; font: italic 400 16pt/1.25 'EBG'; color: #9fd3ff; }
.steps { position: absolute; left: 0.62in; top: 6.45in; font: 600 9pt 'EBG'; letter-spacing: 0.26em; text-transform: uppercase; color: #6fd1c8; }
.steps i { font-style: normal; color: #d63a7a; padding: 0 0.3em; }
.band { position: absolute; left: 0; right: -0.125in; bottom: -0.125in; height: 1.6in; background: #f2a33a; }
.a { position: absolute; left: 0.62in; bottom: 0.72in; font: 600 17pt 'EBG'; letter-spacing: 0.2em; text-transform: uppercase; color: #1c1a4a; }
.ar { position: absolute; left: 0.62in; bottom: 0.45in; font: italic 400 10.5pt 'EBG'; color: #2d2a63; }
.bk .band { left: -0.125in; right: 0; height: 0.75in; }
.bk .q { position: absolute; left: 0.6in; right: 0.55in; top: 0.75in; font: 600 19pt/1.2 'EBG'; color: #ffc845; }
.bk .body { position: absolute; left: 0.6in; right: 0.6in; top: 1.85in; font: 400 11pt/1.42 'EBG'; color: #f3ecdf; text-align: justify; }
.bk .body p { margin: 0 0 0.6em; }
.bk ul { margin: 0.1em 0 0.7em; padding-left: 1em; text-align: left; }
.bk li { margin: 0 0 0.2em; }
.bk li::marker { color: #ffc845; }
.bk .au { position: absolute; left: 0.6in; right: 0.6in; bottom: 1.0in; border-top: 0.75pt solid #4a4789; padding-top: 0.14in; font: 400 9.6pt/1.42 'EBG'; color: #cfcbea; text-align: left; }
.bk .au b { color: #fbf4e6; font-weight: 600; }
.bk .links { position: absolute; left: 0.6in; right: 0.6in; bottom: 0.28in; font: 600 8.5pt 'EBG'; letter-spacing: 0.18em; text-transform: uppercase; color: #1c1a4a; }
.wrap { position: relative; background: #1c1a4a; overflow: hidden; }
.wrap .cv { position: absolute; top: 0.125in; overflow: visible; background: none; }
.spine { position: absolute; top: 0; height: 9.25in; background: #1c1a4a; }
.spine .st { position: absolute; left: 50%%; top: 50%%; width: 8in; margin-left: -4in; margin-top: -0.1in; transform: rotate(90deg);
             text-align: center; font: 600 10pt/0.2in 'EBG'; letter-spacing: 0.14em; text-transform: uppercase; color: #fbf4e6; white-space: nowrap; }
.spine .st b { color: #ffc845; font-weight: 600; }
.spine .sb { position: absolute; left: 0; right: 0; bottom: 0; height: 1.725in; background: #f2a33a; }
""" % {"G": G}

TILES = [(2, "#18a39b", True), (7, "#d63a7a", True), (11, "#3f8fdc", False), (15, "#ef6b4a", False), (4, "#7a5cc7", False), (9, "#2f9e5b", False)]
tiles_html = "".join(
    f'<div class="idx" style="left:{i*0.78}in">{i}</div><div class="tile{" hl" if h else ""}" style="left:{i*0.78}in;background:{c}">{n}</div>'
    for i, (n, c, h) in enumerate(TILES))
STRIPE = '<div class="stripe"><span class="c1"></span><span class="c2"></span><span class="c3"></span><span class="c4"></span></div>'

COVER = f"""<div class="cv">{STRIPE}
<div class="lab">A science-of-learning approach to tech interviews</div>
<div class="tiles">{tiles_html}<div class="arc"></div><div class="tgt">target = 9 &rarr; [0, 1]</div></div>
<div class="t"><span class="d">Decode</span><br>Your Coding<br>Interview</div>
<div class="rule"></div>
<div class="s">Master the Skills,<br>Land Your Dream Job</div>
<div class="steps">Understand<i>·</i>Plan<i>·</i>Execute<i>·</i>Reflect</div>
<div class="band"></div>
<div class="a">Deepak Vishwakarma</div>
<div class="ar">Founder, Parikshaa AI &nbsp;·&nbsp; Mentor to 10,000+ students</div>
</div>"""

BACK = f"""<div class="cv bk">{STRIPE}
<div class="q">Most interview books hand you answers.<br>This one teaches you how to find them.</div>
<div class="body">
<p>You have solved hundreds of problems, yet a new question in a real interview still makes your mind go blank. The problem is not how much you know. It is that you have no method for the questions you haven&rsquo;t seen before.</p>
<p><em>Decode Your Coding Interview</em> gives you that method. Built on the science of learning and the four classic steps of problem-solving, it shows you how to:</p>
<ul>
<li>question a problem statement until the hidden constraints appear</li>
<li>move from a brute-force idea to an optimal solution, one observation at a time</li>
<li>work through seven complete problems, wrong turns included</li>
<li>handle system design rounds with a clear structure</li>
<li>practise with spaced repetition so you remember what you learn</li>
</ul>
<p>Whether you are preparing for your first campus placement or your next big move, this book will change the way you practise.</p>
</div>
<div class="au"><b>Deepak Vishwakarma</b> grew up in Varanasi and studied Computer Science at Lovely Professional University in Punjab. He is the founder of Parikshaa AI, has written for GeeksforGeeks, set problems for HackerEarth, led content at Unstop and Scaler, and mentored more than 10,000 students. In 2020 his ShareChat internship offer was withdrawn during the pandemic. This book is what he learned after that.</div>
<div class="band"></div>
<div class="links">parikshaa.org &nbsp;·&nbsp; topmate.io/deepakvish001</div>
</div>"""

def wrap_html(spine):
    W = 0.125 + 6 + spine + 6 + 0.125
    back = BACK.replace('<div class="cv bk">', '<div class="cv bk" style="left:0.125in">', 1)
    front = COVER.replace('<div class="cv">', f'<div class="cv fp" style="left:{0.125 + 6 + spine}in">', 1)
    spine_txt = '<div class="st"><b>Decode Your Coding Interview</b> &nbsp;·&nbsp; Deepak Vishwakarma</div>' if spine >= 0.3 else ""
    return (f"<html><head><style>{COVER_CSS} @page {{ size: {W}in 9.25in; margin: 0; }} .fp .band {{ left: -{spine}in; }} .fp .stripe {{ left: -{spine}in; }} .spine {{ z-index: 0; }} .fp {{ z-index: 1; }} .spine .st {{ z-index: 2; }}</style></head><body>"
            f'<div class="wrap" style="width:{W}in;height:9.25in">{back}'
            f'<div class="spine" style="left:{6.125}in;width:{spine}in">{spine_txt}</div>{front}</div></body></html>')

def render(html_str):
    return weasyprint.HTML(string=html_str, base_url=B).render()

cover_doc = render(f"<html><head><style>{COVER_CSS}</style></head><body>{COVER}</body></html>")
back_doc = render(f"<html><head><style>{COVER_CSS}</style></head><body>{BACK}</body></html>")

# two passes so roman numerals for preface / how-to are correct
fp = {"preface": "ix", "howto": "xv"}
for _ in range(2):
    fdoc = render(front_html(fp))
    fa = {}
    for i, p in enumerate(fdoc.pages):
        for a in p.anchors:
            fa.setdefault(a, i)
    fp = {"preface": roman(fa["preface"] + 1), "howto": roman(fa["howto"] + 1)}
front_pages = len(fdoc.pages)
pad = front_pages % 2  # keep main page 1 on a right-hand page
fdoc.write_pdf(B + "/front.pdf")
cover_doc.write_pdf(B + "/cover.pdf")
back_doc.write_pdf(B + "/back.pdf")
print("front pages", front_pages, "pad", pad)

def assemble(with_cover):
    out = fitz.open()
    if with_cover:
        out.insert_pdf(fitz.open(B + "/cover.pdf"))
    off_front = len(out)
    out.insert_pdf(fitz.open(B + "/front.pdf"))
    if pad:
        out.new_page(width=432, height=648)
    off_main = len(out)
    out.insert_pdf(fitz.open(B + "/main.pdf"))
    if with_cover:
        if len(out) % 2 == 1:
            out.new_page(width=432, height=648)
        out.insert_pdf(fitz.open(B + "/back.pdf"))
    target = {k: off_main + v for k, v in anchors.items()}
    target.update({k: off_front + v for k, v in fa.items()})
    # convert goto.local links into internal jumps
    for pno in range(off_front, off_main):
        page = out[pno]
        for l in page.get_links():
            uri = l.get("uri") or ""
            if uri.startswith("https://goto.local/"):
                key = uri.rsplit("/", 1)[1]
                page.delete_link(l)
                if key in target:
                    page.insert_link({"kind": fitz.LINK_GOTO, "from": l["from"], "page": target[key], "to": fitz.Point(0, 0)})
    # bookmarks
    toc = []
    if with_cover:
        toc.append([1, "Cover", 1])
    toc += [[1, "Title Page", off_front + 3],
            [1, "Contents", off_front + fa["contents"] + 1],
            [1, "Preface: The Offer That Never Began", off_front + fa["preface"] + 1],
            [1, "How to Use This Book", off_front + fa["howto"] + 1]]
    for p in parts:
        toc.append([1, f"Part {p['num']}: {p['title']}", target[p["id"]] + 1])
        for c in p["chapters"]:
            toc.append([2, f"{c['num']}. {c['title']}", target[c["id"]] + 1])
            if p["num"] != "III":
                for s_ in c["sections"]:
                    toc.append([3, html.unescape(s_["title"]).rstrip(":"), target[s_["id"]] + 1])
    for key, lbl in (("closing", "Closing Words"), ("ack", "Acknowledgements"), ("author", "About the Author")):
        toc.append([1, lbl, target[key] + 1])
    if with_cover:
        toc.append([1, "Back Cover", len(out)])
    out.set_toc(toc)
    out.set_metadata({"title": f"{TITLE}: {SUB}", "author": AUTHOR, "subject": "Coding interview preparation: problem-solving method, worked problems, system design and practice plans",
                      "keywords": "coding interview, DSA, algorithms, data structures, system design, placements, problem solving",
                      "creator": AUTHOR, "producer": AUTHOR})
    labels = []
    if with_cover:
        labels.append({"startpage": 0, "prefix": "Cover", "style": ""})
    labels.append({"startpage": off_front, "style": "r", "firstpagenum": 1})
    labels.append({"startpage": off_main, "style": "D", "firstpagenum": 1})
    if with_cover:
        labels.append({"startpage": len(out) - 1, "prefix": "Back Cover", "style": ""})
    out.set_page_labels(labels)
    return out

ebook = assemble(True)
ebook.save(OUTDIR + "/Decode_Your_Coding_Interview_eBook.pdf", garbage=4, deflate=True)
interior = assemble(False)
interior.save(OUTDIR + "/Decode_Your_Coding_Interview_Print_Interior.pdf", garbage=4, deflate=True)
# cover images for listings
c = fitz.open(B + "/cover.pdf")
c[0].get_pixmap(dpi=300).save(OUTDIR + "/Cover_Front.png")
fitz.open(B + "/back.pdf")[0].get_pixmap(dpi=300).save(OUTDIR + "/Cover_Back.png")
print("ebook pages", len(ebook), "interior pages", len(interior))

# full wrap cover for print (KDP white paper: 0.002252 in per page)
spine = round(len(interior) * 0.002252, 3)
wrap = render(wrap_html(spine))
wrap.write_pdf(OUTDIR + "/Decode_Your_Coding_Interview_Print_Cover_Wrap.pdf")
fitz.open(OUTDIR + "/Decode_Your_Coding_Interview_Print_Cover_Wrap.pdf")[0].get_pixmap(dpi=110).save(B + "/wrap_preview.png")
print("spine", spine)
