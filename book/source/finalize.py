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
@page front { @top-center { content: none; } @bottom-center { content: none; } }
@page plain { @top-center { content: none; } @bottom-center { content: none; } }
body { string-set: booktitle ""; }
.plain { page: plain; }
.front { page: front; }
.titlepage { break-after: page; padding-top: 1.1in; height: 6.2in; position: relative; text-align: center; }
.titlepage .t { font: italic 700 28pt/1.2 'LIT'; margin: 0; }
.titlepage .s { font-style: italic; font-size: 13.5pt; margin-top: 0.35in; }
.titlepage .a { position: absolute; bottom: 0.7in; left: 0; right: 0; text-align: center; }
.titlepage .a .n { font: italic 700 13pt 'LIT'; letter-spacing: 0.18em; text-transform: uppercase; }
.titlepage .a .r { font: italic 500 10.5pt 'LIT'; margin-top: 0.06in; }
.titlepage .pub { position: absolute; bottom: 0.1in; left: 0; right: 0; text-align: center; font: 600 8.5pt 'LIT'; letter-spacing: 0.22em; text-transform: uppercase; }
.dedication { break-after: page; padding-top: 2.2in; text-align: center; font-style: italic; font-size: 12pt; line-height: 1.6; }
.dedication p { text-align: center; }
.dedication .ded-big { font-style: italic; font-weight: 700; font-size: 14pt; margin: 0.25in 0; }
.copyright { break-after: page; padding-top: 0.2in; font-size: 9pt; line-height: 1.5; }
.copyright p { text-align: left; margin: 0 0 0.8em; }
.copyright .ct { font-weight: 700; font-size: 10pt; }
.toc { break-before: page; }
.toc h1, .fm h1 { font: italic 700 20pt/1.2 'LIT'; margin: 0 0 0.3in; padding-top: 0.45in; bookmark-level: none; }
.toc .p { font: italic 700 8.5pt 'LIT'; letter-spacing: 0.2em; text-transform: uppercase; margin: 0.9em 0 0.2em; break-after: avoid; }
.toc .row { margin: 0; text-align: left; line-height: 1.45; }
.toc .row::after { content: leader(". ") attr(data-p); font: 500 10pt 'LIT'; }
.toc .ch { font: italic 700 10.2pt 'LIT'; margin-top: 0.2em; }
.toc .ch .num { display: inline-block; width: 1.8em; }
.toc .sec { font: 500 9.8pt 'LIT'; padding-left: 1.8em; }
.toc .fmrow { font: 500 10.4pt 'LIT'; }
.fm { break-before: page; }
.fm h1 { string-set: none; }
.fm p { text-align: justify; }
.fm .leadin { font-weight: 700; }
.fm .sig { text-align: right; font-style: italic; margin-top: 1em; }
.fm dl { margin: 0 0 0.8em; }
.fm dt { font-style: italic; font-weight: 700; margin-top: 0.6em; }
.fm dd { margin: 0.1em 0 0 0; text-align: justify; }
"""

MAIN_PAGES = len(fitz.open(B + "/main.pdf"))

INDEX_TERMS = [
    ("Backtracking", r"backtracking"), ("Base 62 encoding", r"base 62|base62"),
    ("Behavioral interview", r"behavio(u)?ral"), ("Big-O notation", r"big-o"),
    ("Binary search", r"binary search(?! tree)"), ("Binary search tree", r"binary search tree"),
    ("Binary tree", r"binary tree"), ("Breadth-first search (BFS)", r"breadth[- ]first|\bBFS\b"),
    ("Brute force", r"brute[- ]?force"), ("Cache", r"\bcach(e|ing)"),
    ("Campus placement", r"campus placement|placement drive|placement season"),
    ("Clarifying questions", r"clarifying question"), ("Class diagram", r"class diagram"),
    ("Constraints", r"\bconstraints?\b"), ("Deliberate practice", r"deliberate practice"),
    ("Depth-first search (DFS)", r"depth[- ]first|\bDFS\b"), ("Divide and conquer", r"divide (and|&) conquer"),
    ("Dynamic programming", r"dynamic[- ]programming"), ("Edge cases", r"edge[- ]cases?"),
    ("Feedback", r"\bfeedback\b"), ("Flashcards", r"flashcards?"),
    ("Focused and diffuse modes", r"diffuse"), ("Graph", r"\bgraphs?\b"), ("Greedy algorithms", r"\bgreedy\b"),
    ("Hash table", r"hash ?tables?|hash ?maps?|hashtable"), ("Heap", r"\bheaps?\b"),
    ("HR interview", r"\bHR\b"), ("Index (array)", r"\bindices\b"),
    ("Linked list", r"linked ?lists?"), ("Load balancer", r"load balancer"),
    ("Long-term memory", r"long-term memory"), ("Memoization", r"memoi[sz]ation"),
    ("Merge sort", r"merge sort"), ("Model, View, Controller", r"model layer|\bMVC\b|model, view"),
    ("Neuroplasticity", r"neuroplasticity"), ("Online assessment (OA)", r"online assessment|\bOAs?\b"),
    ("Onsite interview", r"onsite"), ("Overflow", r"overflow"), ("Partial scoring", r"partial (scoring|marks)"),
    ("Phone interview", r"phone interview"), ("Pólya, George", r"P[óo]lya"),
    ("Proctoring", r"proctor"), ("Pseudocode", r"pseudocode"), ("Queue", r"\bqueues?\b"),
    ("Quick sort", r"quick ?sort"), ("Rate limiting", r"rate-limit|rate limit"),
    ("Recursion", r"recursi(on|ve)"), ("Sharding", r"\bshard"), ("Short-term memory", r"short-term memory"),
    ("Sliding window", r"sliding window"), ("Space complexity", r"space complexity"),
    ("Spaced repetition", r"spaced[- ]repetition"), ("Stack", r"\bstacks?\b"),
    ("STAR method", r"\bSTAR\b"), ("Story bank", r"story bank"),
    ("System design", r"system design"), ("Test cases", r"test cases?"),
    ("Time complexity", r"time complexity"), ("Trade-offs", r"trade-offs?"),
    ("Trie", r"\btries\b|\btrie\b"), ("Two pointers", r"two pointers|fast and slow"),
    ("URL shortener", r"url shortener"), ("Whiteboard", r"whiteboard"),
    ("Two Sum (problem)", r"two sum"), ("Missing Numbers (problem)", r"missing numbers"),
    ("Obstacle Grid (problem)", r"obstacle grid"), ("Rotate List (problem)", r"rotate list"),
    ("No Repeating Characters (problem)", r"no repeating characters"),
    ("Point To Next (problem)", r"point to next"), ("Jump Game (problem)", r"jump game"),
    ("LeetCode", r"leetcode"), ("HackerRank", r"hackerrank"), ("Glassdoor", r"glassdoor"),
]
_MAIN_TEXT = []
for _pg in fitz.open(B + "/main.pdf"):
    t = _pg.get_text()
    t = re.sub(r"(\w)-\n(\w)", r"\1\2", t)
    _MAIN_TEXT.append(re.sub(r"\s+", " ", t))

def index_html(moff):
    groups = {}
    for label, pat in INDEX_TERMS:
        rx = re.compile(pat, re.I if pat.lower() == pat or "(?" in pat else 0)
        pages = [i + 1 + moff for i, t in enumerate(_MAIN_TEXT) if rx.search(t)]
        if not pages:
            raise ValueError(f"index term not found in book: {label}")
        if len(pages) > 12:
            pages = pages[:12]
        # collapse runs: 12, 13, 14 -> 12-14
        runs, start, prev = [], pages[0], pages[0]
        for pg in pages[1:] + [None]:
            if pg is not None and pg == prev + 1:
                prev = pg
                continue
            runs.append(f"{start}&ndash;{prev}" if prev != start else str(start))
            if pg is not None:
                start = prev = pg
        key = re.sub(r"[^A-Za-z]", "", label)[0].upper() if label[0] != "P" or not label.startswith("Pólya") else "P"
        groups.setdefault(key, []).append(f'<p class="idx-entry">{html.escape(label)}, {", ".join(runs)}</p>')
    body = "".join(f'<div class="idx-letter">{k}</div>' + "".join(sorted(v, key=lambda x: re.sub("<[^>]+>", "", x).lower()))
                   for k, v in sorted(groups.items()))
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{main_css}"
            ".idx-cols { columns: 2; column-gap: 0.25in; font-size: 9pt; line-height: 1.4; }"
            ".idx-letter { font-style: italic; font-weight: 700; font-size: 11pt; margin: 0.5em 0 0.15em; break-after: avoid; }"
            ".idx-entry { text-align: left; margin: 0 0 0.12em; padding-left: 1em; text-indent: -1em; }"
            "</style></head><body><section class='backmatter' id='index' style='break-before: auto'>"
            "<h1 class='bm-title'>Index</h1><div class='idx-cols'>" + body + "</div></section></body></html>")

def back_items():
    items = [("closing", "Closing Words"), ("appA", "Appendix A: Cheat Sheets")]
    if "appB" in anchors:
        items.append(("appB", "Appendix B: Solutions in C++ and Java"))
    items += [("ack", "Acknowledgements"), ("author", "About the Author")]
    return items

def link(id_):
    return f"https://goto.local/{id_}"

def toc_html(fpages, moff):
    r = ['<section class="toc front" id="contents"><h1>Contents</h1>']
    for key, lbl in (("preface", "Preface: The Offer That Never Began"), ("howto", "How to Use This Book")):
        r.append(f'<div class="row fmrow" data-p="{fpages.get(key, "x")}"><a href="{link(key)}">{lbl}</a></div>')
    for p in parts:
        r.append(f'<div class="p"><a href="{link(p["id"])}">Part {p["num"]} &nbsp;·&nbsp; {html.escape(p["title"])}</a></div>')
        for c in p["chapters"]:
            r.append(f'<div class="row ch" data-p="{anchors[c["id"]] + 1 + moff}"><a href="{link(c["id"])}"><span class="num">{c["num"]}</span>{html.escape(c["title"])}</a></div>')
            if p["num"] != "III":
                for s_ in c["sections"]:
                    t = s_["title"].replace("“", '"').replace("”", '"')
                    t = html.escape(re.sub(r":$", "", html.unescape(t)))
                    r.append(f'<div class="row sec" data-p="{anchors[s_["id"]] + 1 + moff}"><a href="{link(s_["id"])}">{t}</a></div>')
    r.append('<div class="p">Back Matter</div>')
    for key, lbl in back_items():
        r.append(f'<div class="row fmrow" data-p="{anchors[key] + 1 + moff}"><a href="{link(key)}">{lbl}</a></div>')
    r.append(f'<div class="row fmrow" data-p="{MAIN_PAGES + 1 + moff}"><a href="{link("index")}">Index</a></div>')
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
<p>The book is organized in five parts. You can read it front to back, but each part also stands on its own.</p>
<dl>
<dt>Part I &middot; Foundations</dt><dd>How learning works, what a tech interview looks like from the first recruiter call to the onsite rounds, how campus placements and online assessments work in India, and the vocabulary of data structures and algorithms you need to own.</dd>
<dt>Part II &middot; The Problem-Solving Method</dt><dd>The four steps: understand the problem, devise a plan, carry it out, and look back. Then a practice blueprint that uses spaced repetition and reflection so the method sticks.</dd>
<dt>Part III &middot; Worked Problems</dt><dd>Seven problems solved in full, from Two Sum to Jump Game. Each one follows the same four steps, shows the dead ends as well as the final answer, and ends with five LeetCode problems to practice the same idea.</dd>
<dt>Part IV &middot; System Design and HR Interviews</dt><dd>How to approach open-ended design questions, a complete URL shortener design, and how to prepare for behavioral and HR rounds.</dd>
<dt>Part V &middot; Practice, Plans and Resources</dt><dd>A checklist, a sample weekly schedule, curated question lists and further reading.</dd>
<dt>Appendices and Index</dt><dd>Cheat sheets for quick revision, the seven final solutions in C++ and Java, and an index of key terms.</dd>
</dl>
<p><strong>A few suggestions.</strong> Don&rsquo;t try to read this in one sitting. In Part III, stop when you reach a problem statement and attempt it yourself for twenty to thirty minutes before reading on; you will learn far more from your own wrong turns than from mine. Most code is in Python because it reads almost like pseudocode, but practice in the language you will use in the interview. Come back to each worked problem a week later and solve it again from a blank page. And keep a notebook of every mistake you make, because that notebook will become the most valuable book you own.</p>
<p><strong>Conventions.</strong> Code and identifiers appear in <code>monospace</code>. Shaded boxes marked <span class="note-label">Note</span> contain tips and warnings worth pausing on.</p>
</section>
"""

def front_html(fpages, moff=0):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{FRONT_CSS}</style></head><body>
<section class="titlepage plain">
  <div class="t">Decode Your<br>Coding Interview</div>
  <div class="s">{SUB}</div>
  <div class="a"><div class="n">{AUTHOR}</div><div class="r">Founder, Parikshaa AI</div></div>
  <div class="pub">Varanasi &nbsp;·&nbsp; India</div>
</section>
<section class="copyright plain">
<p class="ct">{TITLE}: {SUB}</p>
<p>Copyright &copy; 2024 Deepak Vishwakarma. All rights reserved.</p>
<p>No part of this book may be reproduced, stored in a retrieval system, or transmitted in any form or by any means, electronic, mechanical, photocopying, recording or otherwise, without the prior written permission of the author, except for brief quotations in reviews and articles.</p>
<p>The information in this book is provided in good faith and without warranty. Interview formats differ between companies and change over time; the author is not responsible for outcomes arising from the use of this material. Code samples may be used freely for personal practice.</p>
<p>Company and product names mentioned in this book, including Google, Microsoft, Amazon, ShareChat, LeetCode, HackerRank and others, are trademarks of their respective owners. They are used for identification only and do not imply any affiliation or endorsement.</p>
<p>First edition: 26 May 2024<br>Revised edition: December 2026<br>Published by the author, Varanasi, Uttar Pradesh, India<br>www.parikshaa.org</p>
</section>
<section class="dedication plain"><p>To every student who opened an offer letter,<br>and a few weeks later, a letter taking it back.</p><p class="ded-big">An offer can be withdrawn.<br>What you have learned cannot.</p><p>Keep learning. Your turn will come.</p></section>
{toc_html(fpages, moff)}
{PREFACE}
{HOWTO}
</body></html>"""

# ---------------- cover
L = S + "/fonts/ns/package/files"
INK, GOLD, PAPER, SOFT = "#141414", "#c8a45a", "#f5f1e8", "#bdb7ab"
COVER_CSS = """
@font-face { font-family: 'LIT'; src: url('%(L)s/noto-sans-latin-400-normal.woff2'); font-weight: 400; font-style: normal; }
@font-face { font-family: 'LIT'; src: url('%(L)s/noto-sans-latin-400-italic.woff2'); font-weight: 400; font-style: italic; }
@font-face { font-family: 'LIT'; src: url('%(L)s/noto-sans-latin-600-normal.woff2'); font-weight: 600; font-style: normal; }
@font-face { font-family: 'LIT'; src: url('%(L)s/noto-sans-latin-700-normal.woff2'); font-weight: 700; font-style: normal; }
@font-face { font-family: 'LIT'; src: url('%(L)s/noto-sans-latin-700-italic.woff2'); font-weight: 700; font-style: italic; }
@page { size: 6in 9in; margin: 0; }
html, body { margin: 0; }
.cv { width: 6in; height: 9in; background: %(INK)s; color: %(PAPER)s; position: relative; overflow: hidden; break-after: page; font-family: 'LIT'; }
.frame { position: absolute; left: 0.32in; right: 0.32in; top: 0.32in; bottom: 0.32in; border: 0.6pt solid %(GOLD)s; }
.lab { position: absolute; left: 0.75in; right: 0.6in; top: 0.85in; font: 600 6.9pt 'LIT'; letter-spacing: 0.2em; white-space: nowrap; text-transform: uppercase; color: %(GOLD)s; }
.t { position: absolute; left: 0.72in; right: 0.5in; top: 2.25in; font: italic 700 40pt/1.12 'LIT'; color: %(PAPER)s; letter-spacing: -0.01em; }
.rule { position: absolute; left: 0.75in; top: 5.0in; width: 0.9in; height: 1.6pt; background: %(GOLD)s; }
.s { position: absolute; left: 0.75in; right: 0.75in; top: 5.0in; font: italic 400 15pt/1.35 'LIT'; color: %(SOFT)s; }
.a { position: absolute; left: 0.75in; bottom: 1.12in; font: italic 700 13.5pt 'LIT'; letter-spacing: 0.24em; text-transform: uppercase; color: %(PAPER)s; }
.ar { position: absolute; left: 0.75in; bottom: 0.82in; font: italic 400 9.6pt 'LIT'; color: %(GOLD)s; }
.bk .q { position: absolute; left: 0.75in; right: 0.75in; top: 0.85in; font: italic 700 14.5pt/1.35 'LIT'; color: %(PAPER)s; }
.bk .qr { position: absolute; left: 0.75in; top: 1.78in; width: 0.9in; height: 1.6pt; background: %(GOLD)s; }
.bk .body { position: absolute; left: 0.75in; right: 0.75in; top: 2.05in; font: 400 10.2pt/1.5 'LIT'; color: #e6e1d6; text-align: left; }
.bk .body p { margin: 0 0 0.6em; }
.bk ul { margin: 0.1em 0 0.7em; padding-left: 1em; }
.bk li { margin: 0 0 0.2em; }
.bk li::marker { color: %(GOLD)s; }
.bk .au { position: absolute; left: 0.75in; right: 0.75in; bottom: 1.15in; padding-top: 0; font: 400 8.8pt/1.5 'LIT'; color: %(SOFT)s; }
.bk .au b { color: %(PAPER)s; font-weight: 600; }
.bk .links { position: absolute; left: 0.75in; right: 0.75in; bottom: 0.72in; font: 600 7.6pt 'LIT'; letter-spacing: 0.2em; text-transform: uppercase; color: %(GOLD)s; }
.wrap { position: relative; background: %(INK)s; overflow: hidden; }
.wrap .cv { position: absolute; top: 0.125in; overflow: visible; }
.spine { position: absolute; top: 0; height: 9.25in; background: %(INK)s; }
.spine .st { position: absolute; left: 50%%; top: 50%%; width: 8in; margin-left: -4in; margin-top: -0.1in; transform: rotate(90deg);
             text-align: center; font: 600 9pt/0.2in 'LIT'; letter-spacing: 0.16em; text-transform: uppercase; color: %(PAPER)s; white-space: nowrap; }
.spine .st b { color: %(GOLD)s; font-weight: 600; }
""" % {"L": L, "INK": INK, "GOLD": GOLD, "PAPER": PAPER, "SOFT": SOFT}

COVER = """<div class="cv"><div class="frame"></div>
<div class="lab">A science-of-learning approach to tech interviews</div>
<div class="t">Decode<br>Your Coding<br>Interview</div>
<div class="s">Master the Skills,<br>Land Your Dream Job</div>
<div class="a">Deepak Vishwakarma</div>
<div class="ar">Founder, Parikshaa AI &nbsp;·&nbsp; Mentor to 10,000+ students</div>
</div>"""

BACK = """<div class="cv bk"><div class="frame"></div>
<div class="q">Most interview books hand you answers.<br>This one teaches you how to find them.</div>
<div class="body">
<p>You have solved hundreds of problems, yet a new question in a real interview still makes your mind go blank. The problem is not how much you know. It is that you have no method for the questions you haven&rsquo;t seen before.</p>
<p><em>Decode Your Coding Interview</em> gives you that method. Built on the science of learning and the four classic steps of problem-solving, it shows you how to:</p>
<ul>
<li>question a problem statement until the hidden constraints appear</li>
<li>move from a brute-force idea to an optimal solution, one observation at a time</li>
<li>work through seven complete problems, wrong turns included</li>
<li>handle online assessments, system design and HR rounds with a clear plan</li>
<li>practice with spaced repetition so you remember what you learn</li>
</ul>
<p>Whether you are preparing for your first campus placement or your next big move, this book will change the way you practice.</p>
</div>
<div class="au"><b>Deepak Vishwakarma</b> grew up in Varanasi and studied Computer Science at Lovely Professional University in Punjab. He is the founder of Parikshaa AI, has written for GeeksforGeeks, set problems for HackerEarth, led content at Unstop and Scaler, and mentored more than 10,000 students. In 2020 his ShareChat internship offer was withdrawn during the pandemic. This book is what he learned after that.</div>
<div class="links">parikshaa.org &nbsp;·&nbsp; topmate.io/deepakvish001</div>
</div>"""

def wrap_html(spine):
    W = 0.125 + 6 + spine + 6 + 0.125
    back = BACK.replace('<div class="cv bk">', '<div class="cv bk" style="left:0.125in">', 1)
    front = COVER.replace('<div class="cv">', f'<div class="cv" style="left:{0.125 + 6 + spine}in">', 1)
    spine_txt = '<div class="st"><b>Decode Your Coding Interview</b> &nbsp;·&nbsp; Deepak Vishwakarma</div>' if spine >= 0.25 else ""
    return (f"<html><head><style>{COVER_CSS} @page {{ size: {W}in 9.25in; margin: 0; }}</style></head><body>"
            f'<div class="wrap" style="width:{W}in;height:9.25in">{back}'
            f'<div class="spine" style="left:6.125in;width:{spine}in">{spine_txt}</div>{front}</div></body></html>')

def render(html_str):
    return weasyprint.HTML(string=html_str, base_url=B).render()

cover_doc = render(f"<html><head><style>{COVER_CSS}</style></head><body>{COVER}</body></html>")
back_doc = render(f"<html><head><style>{COVER_CSS}</style></head><body>{BACK}</body></html>")

# front matter: render once to measure, then once per edition with final page numbers
fdoc = render(front_html({"preface": "000", "howto": "000"}, 0))
fa = {}
for i, p in enumerate(fdoc.pages):
    for a in p.anchors:
        fa.setdefault(a, i)
front_pages = len(fdoc.pages)
pad = front_pages % 2  # print: keep chapter 1 on a right-hand page
EDITIONS = {"ebook": (1, 0), "print": (0, pad)}   # (pages before front matter, blank pad)
for ed, (coff, pd) in EDITIONS.items():
    moff = coff + front_pages + pd
    fpn = {"preface": coff + fa["preface"] + 1, "howto": coff + fa["howto"] + 1}
    d = render(front_html(fpn, moff))
    assert len(d.pages) == front_pages, "front matter length changed"
    d.write_pdf(B + f"/front_{ed}.pdf")
    render(index_html(moff)).write_pdf(B + f"/index_{ed}.pdf")
cover_doc.write_pdf(B + "/cover.pdf")
back_doc.write_pdf(B + "/back.pdf")
print("front pages", front_pages, "pad", pad)

from fontTools.ttLib import TTFont
_ft = TTFont(S + "/fonts/ns/package/files/noto-sans-latin-500-normal.woff2"); _ft.flavor = None
FOLIO_TTF = B + "/folio.ttf"; _ft.save(FOLIO_TTF)
FOLIO_FONT = fitz.Font(fontfile=FOLIO_TTF)

def assemble(with_cover):
    out = fitz.open()
    if with_cover:
        out.insert_pdf(fitz.open(B + "/cover.pdf"))
    off_front = len(out)
    out.insert_pdf(fitz.open(B + ("/front_ebook.pdf" if with_cover else "/front_print.pdf")))
    if pad and not with_cover:
        out.new_page(width=432, height=648)
    off_main = len(out)
    out.insert_pdf(fitz.open(B + "/main.pdf"))
    off_index = len(out)
    out.insert_pdf(fitz.open(B + ("/index_ebook.pdf" if with_cover else "/index_print.pdf")))
    if with_cover:
        if False and len(out) % 2 == 1:
            out.new_page(width=432, height=648)
        out.insert_pdf(fitz.open(B + "/back.pdf"))
    target = {k: off_main + v for k, v in anchors.items()}
    target.update({k: off_front + v for k, v in fa.items()})
    target["index"] = off_index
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
    toc += [[1, "Title Page", off_front + 1],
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
    for key, lbl in back_items():
        toc.append([1, lbl, target[key] + 1])
    toc.append([1, "Index", off_index + 1])
    if with_cover:
        toc.append([1, "Back Cover", len(out)])
    out.set_toc(toc)
    out.set_metadata({"title": f"{TITLE}: {SUB}", "author": AUTHOR, "subject": "Coding interview preparation: problem-solving method, worked problems, system design and practice plans",
                      "keywords": "coding interview, DSA, algorithms, data structures, system design, placements, problem solving",
                      "creator": AUTHOR, "producer": AUTHOR})
    # page numbers = the PDF viewer's page numbers; none on cover, title, copyright, dedication, blank or back cover pages
    first_numbered = off_front + fa["contents"]
    last = len(out) - (1 if with_cover else 0)
    for pno in range(first_numbered, last):
        page = out[pno]
        if not page.get_text().strip():
            continue
        rel = pno - (off_main if pno >= off_main else off_front)
        right = rel % 2 == 0
        W, H = page.rect.width, page.rect.height
        cx = (0.8 + (6 - 1.4) / 2) * 72 if right else (0.6 + (6 - 1.4) / 2) * 72
        txt = str(pno + 1)
        w = FOLIO_FONT.text_length(txt, fontsize=10)
        page.insert_text((cx - w / 2, H - 0.42 * 72), txt, fontsize=10, fontname="folio", fontfile=FOLIO_TTF, color=(0, 0, 0))
    labels = [{"startpage": 0, "style": "D", "firstpagenum": 1}]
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
