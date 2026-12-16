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
@page front { @bottom-right { content: counter(page, lower-roman); } @bottom-left { content: none; } @top-left { content: none; } @top-right { content: none; } }
@page front:left { @bottom-left { content: counter(page, lower-roman); font: 400 8.5pt 'Inter'; color: #555; } @bottom-right { content: none; } }
@page plain { @bottom-right { content: none; } @bottom-left { content: none; } @top-left { content: none; } @top-right { content: none; } }
body { string-set: booktitle ""; }
.plain { page: plain; }
.front { page: front; }
.halftitle { break-after: page; padding-top: 2.6in; text-align: center; }
.halftitle h1 { font: 600 20pt 'Inter'; letter-spacing: -0.01em; margin: 0; bookmark-level: none; }
.blank { break-after: page; height: 1px; }
.titlepage { break-before: right; break-after: page; padding-top: 1.7in; height: 8in; position: relative; }
.titlepage .t { font: 800 34pt/1.05 'Inter'; letter-spacing: -0.025em; margin: 0; }
.titlepage .rule { width: 1.1in; border-top: 2.5pt solid var(--accent); margin: 0.3in 0 0.25in; }
.titlepage .s { font-style: italic; font-size: 15pt; color: #333; }
.titlepage .a { position: absolute; bottom: 0.6in; left: 0; }
.titlepage .a .n { font: 600 13pt 'Inter'; letter-spacing: 0.02em; }
.titlepage .a .r { font: 400 9.5pt 'Inter'; color: var(--muted); margin-top: 0.06in; }
.copyright { break-after: page; padding-top: 4.2in; font-size: 8.4pt; line-height: 1.45; color: #333; }
.copyright p { text-align: left; margin: 0 0 0.7em; }
.copyright .ct { font: 600 9pt 'Inter'; color: var(--ink); margin-bottom: 0.15em; }
.dedication { break-before: right; break-after: page; padding-top: 2.8in; text-align: center; font-style: italic; font-size: 12pt; line-height: 1.6; }
.dedication p { text-align: center; }
.toc { break-before: right; }
.toc h1, .fm h1 { font: 700 22pt/1.15 'Inter'; margin: 1.1in 0 0.4in; padding-bottom: 0.2in; border-bottom: 0.75pt solid var(--rule); bookmark-level: none; }
.toc .p { font: 600 8pt 'Inter'; letter-spacing: 0.22em; text-transform: uppercase; color: var(--accent); margin: 0.95em 0 0.3em; break-after: avoid; }
.toc .row { margin: 0.04em 0; text-align: left; line-height: 1.38; }
.toc .row::after { content: leader('.') attr(data-p); font: 400 9pt 'Inter'; color: #444; }
.toc .ch { font: 600 9.8pt 'Inter'; font-style: normal; margin-top: 0.35em; break-after: avoid; }
.toc .ch .num { display: inline-block; width: 1.9em; color: var(--accent); }
.toc .sec { font: 400 9pt 'SS4'; color: #333; padding-left: 1.9em; }
.toc .fmrow { font: 400 10.2pt 'SS4'; }
.fm { break-before: right; }
.fm h1 { string-set: none; }
.fm p { text-align: justify; }
.fm .open { font-size: 11pt; }
.fm .leadin { font: 600 9.6pt 'Inter'; letter-spacing: 0.06em; text-transform: uppercase; }
.fm blockquote { margin: 1em 1.2em; font-style: italic; color: #333; border-left: 2pt solid var(--rule); padding-left: 0.9em; }
.fm .sig { text-align: right; font-style: italic; margin-top: 1.4em; }
.fm dl { margin: 0.4em 0 1em; }
.fm dt { font: 600 10pt 'Inter'; margin-top: 0.7em; }
.fm dd { margin: 0.15em 0 0 0; }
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
<p class="open"><span class="leadin">On 16 April 2020,</span> I received an offer letter from ShareChat for a six-month Software Development Engineer internship in Bengaluru, starting on 1 June. I had graduated from Lovely Professional University the year before and had just finished the Scaler fellowship. For someone from Jabalpur, a letter like that from one of India&rsquo;s fastest-growing startups felt like a door finally opening.</p>
<p>The country had gone into a nationwide lockdown three weeks earlier. Like everyone else, I assumed it would be over in a month or two. I read the letter many times. I started planning the move to Bengaluru.</p>
<p>Before June arrived, a second letter came. Because of &ldquo;certain unavoidable circumstances,&rdquo; it said, the company was required to retract the offer. It was a kind letter. It said they hoped to work with me in the future and wished me the very best. It was also final.</p>
<p>That was not the only door that closed that spring. At the same time I was partway through interview processes with Google, Microsoft and Amazon for international roles. Rounds I had prepared for over many months simply stopped in the middle. Some were put on hold, some went quiet, and none of them reached the end. Nobody had done anything wrong. The world had hit pause, and hiring paused with it.</p>
<p>I won&rsquo;t pretend that was easy. But a few weeks into that silence I noticed something. The letters could be taken back. What I had learned while preparing for those interviews could not. The habit of slowing down to understand a problem, the instinct to start with a small example, the discipline of testing my own code before anyone else did: all of that was still mine. So I kept doing the one thing nobody could cancel. I kept solving problems, and I started helping other people solve them.</p>
<p>That year I was teaching Java and data structures with upGrad, setting problems for HackerEarth and writing for GeeksforGeeks. Over the next few years that grew into leading technical content at Unstop, managing content for InterviewBit and Scaler, founding ByteSkill, and today building Parikshaa AI, an assessment platform used by engineering colleges for coding tests and placements. Along the way I have mentored more than ten thousand students and written more than five hundred DSA problems. I have now sat on every side of the table: the candidate who was waiting, the teacher in the classroom, the person writing the questions, and the founder building the tools that run the tests.</p>
<p>Across all of it, I kept seeing the same pattern. The students who struggle are rarely the ones who know the least. They are the ones who have memorised solutions without a method for finding new ones. Put them in front of an unfamiliar question with an interviewer watching, and the memorised answers vanish.</p>
<p>This book is my attempt to give you the method. It is built on what research tells us about how people actually learn, on a four-step approach to problem-solving that has been around since George P&oacute;lya wrote <em>How to Solve It</em> in 1945, and on seven problems worked through slowly, wrong turns included, so you can watch the method operate.</p>
<p>Offer letters can be withdrawn and hiring can freeze overnight. The way you think stays with you. Build that, and you can walk into any interview room, in any year, and do your best work.</p>
<p class="sig">Deepak Vishwakarma<br>Jabalpur, Madhya Pradesh</p>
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
</section>
<section class="copyright plain">
<p class="ct">{TITLE}: {SUB}</p>
<p>Copyright &copy; 2026 Deepak Vishwakarma. All rights reserved.</p>
<p>No part of this book may be reproduced, stored in a retrieval system, or transmitted in any form or by any means, electronic, mechanical, photocopying, recording or otherwise, without the prior written permission of the author, except for brief quotations in reviews and articles.</p>
<p>The information in this book is provided in good faith and without warranty. Interview formats differ between companies and change over time; the author is not responsible for outcomes arising from the use of this material. Code samples may be used freely for personal practice.</p>
<p>Company and product names mentioned in this book, including Google, Microsoft, Amazon, ShareChat, LeetCode, HackerRank and others, are trademarks of their respective owners. They are used for identification only and do not imply any affiliation or endorsement.</p>
<p>First edition, December 2026<br>Published by the author, Jabalpur, Madhya Pradesh, India<br>www.parikshaa.org</p>
<p>Set in Source Serif 4, Inter and JetBrains Mono.</p>
</section>
<section class="dedication plain"><p>For every student who opened an offer letter,<br>and a few weeks later, a letter taking it back.</p><p>The skills stay with you.</p></section>
<div class="blank plain"></div>
{toc_html(fpages)}
{PREFACE}
{HOWTO}
</body></html>"""

# ---------------- cover
COVER_CSS = """
@font-face { font-family: 'SS4'; src: url('%s/source-serif-4-latin-400-italic.woff2'); font-style: italic; }
@font-face { font-family: 'SS4'; src: url('%s/source-serif-4-latin-400-normal.woff2'); font-style: normal; }
@page { size: 7in 10in; margin: 0; }
html, body { margin: 0; }
.cv { width: 7in; height: 10in; background: #13202f; color: #f1ece2; position: relative; overflow: hidden; break-after: page; }
.cv .band { position: absolute; left: 0; top: 0; width: 0.32in; height: 10in; background: #c4552f; }
.cv .lab { position: absolute; left: 0.85in; top: 0.85in; font: 500 8.5pt 'Inter'; letter-spacing: 0.28em; text-transform: uppercase; color: #c9bfae; }
.cv .t { position: absolute; left: 0.8in; top: 1.95in; width: 5.9in; font: 800 58pt/0.98 'Inter'; letter-spacing: -0.035em; color: #f6f1e7; }
.cv .rule { position: absolute; left: 0.85in; top: 4.55in; width: 1.3in; border-top: 3pt solid #c4552f; }
.cv .s { position: absolute; left: 0.85in; top: 4.8in; font: italic 17pt 'SS4'; color: #e4dccd; }
.cv pre { position: absolute; left: 0.85in; top: 6.1in; margin: 0; font: 400 10pt/1.6 'JetBrains Mono'; color: #7f8fa3; }
.cv pre b { color: #e39a73; font-weight: 500; }
.cv pre i { color: #9fb07a; font-style: normal; }
.cv .a { position: absolute; left: 0.85in; bottom: 0.85in; font: 600 14pt 'Inter'; letter-spacing: 0.18em; text-transform: uppercase; color: #f6f1e7; }
.cv .ar { position: absolute; left: 0.85in; bottom: 0.6in; font: 400 9pt 'Inter'; color: #a9b3bf; letter-spacing: 0.04em; }
.bk .q { position: absolute; left: 0.85in; right: 0.7in; top: 0.9in; font: 700 18.5pt/1.22 'Inter'; letter-spacing: -0.015em; color: #f6f1e7; }
.bk .body { position: absolute; left: 0.85in; right: 0.85in; top: 2.05in; font: 10.5pt/1.55 'SS4'; color: #e4dccd; }
.bk .body p { margin: 0 0 0.75em; }
.bk ul { margin: 0.2em 0 0.9em; padding-left: 1.1em; }
.bk li { margin: 0 0 0.3em; }
.bk li::marker { color: #e39a73; }
.bk .au { position: absolute; left: 0.85in; right: 0.85in; bottom: 0.85in; border-top: 1pt solid #3a4a5c; padding-top: 0.2in; font: 9pt/1.5 'Inter'; color: #b8c0ca; }
.bk .au b { color: #f6f1e7; font-weight: 600; }
""" % (S + "/fonts/package/files", S + "/fonts/package/files")

COVER = """<div class="cv"><div class="band"></div>
<div class="lab">A science-of-learning approach to tech interviews</div>
<div class="t">Decode<br>Your Coding<br>Interview</div>
<div class="rule"></div>
<div class="s">Master the Skills, Land Your Dream Job</div>
<pre><b>def</b> solve(problem):
    understand(problem)      <i># step 1</i>
    plan = devise(problem)   <i># step 2</i>
    result = carry_out(plan) <i># step 3</i>
    <b>return</b> look_back(result) <i># step 4</i></pre>
<div class="a">Deepak Vishwakarma</div>
<div class="ar">Founder, Parikshaa AI &nbsp;·&nbsp; Mentor to 10,000+ students</div>
</div>"""

BACK = """<div class="cv bk"><div class="band"></div>
<div class="q">Most interview books hand you answers.<br>This one teaches you how to find them.</div>
<div class="body">
<p>You have solved hundreds of problems, yet a new question in a real interview still makes your mind go blank. The problem is not how much you know. It is that you have no method for the questions you haven&rsquo;t seen before.</p>
<p><em>Decode Your Coding Interview</em> gives you that method. Built on the science of learning and the four classic steps of problem-solving, it shows you how to:</p>
<ul>
<li>question a problem statement until the hidden constraints appear</li>
<li>move from a brute-force idea to an optimal solution, one observation at a time</li>
<li>work through seven complete problems, wrong turns included</li>
<li>handle system design and behavioural rounds with a clear structure</li>
<li>practise with spaced repetition so you remember what you learn</li>
</ul>
<p>Whether you are preparing for your first campus placement or your next big move, this book will change the way you practise.</p>
</div>
<div class="au"><b>Deepak Vishwakarma</b> is the founder of Parikshaa AI and leads technical training at Baderia Global Institute, Jabalpur. He has written for GeeksforGeeks, set problems for HackerEarth, led content at Unstop and Scaler, and mentored more than 10,000 students. In 2020 his ShareChat internship offer was withdrawn during the pandemic. This book is what he learned after that.</div>
</div>"""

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
        out.new_page(width=504, height=720)
    off_main = len(out)
    out.insert_pdf(fitz.open(B + "/main.pdf"))
    if with_cover:
        if len(out) % 2 == 1:
            out.new_page(width=504, height=720)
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
