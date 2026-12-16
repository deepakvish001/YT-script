L = S + "/fonts/lit/package/files"
INK, GOLD, PAPER, SOFT = "#141414", "#c8a45a", "#f5f1e8", "#bdb7ab"
COVER_CSS = """
@font-face { font-family: 'LIT'; src: url('%(L)s/literata-latin-400-normal.woff2'); font-weight: 400; font-style: normal; }
@font-face { font-family: 'LIT'; src: url('%(L)s/literata-latin-400-italic.woff2'); font-weight: 400; font-style: italic; }
@font-face { font-family: 'LIT'; src: url('%(L)s/literata-latin-600-normal.woff2'); font-weight: 600; font-style: normal; }
@font-face { font-family: 'LIT'; src: url('%(L)s/literata-latin-700-normal.woff2'); font-weight: 700; font-style: normal; }
@page { size: 6in 9in; margin: 0; }
html, body { margin: 0; }
.cv { width: 6in; height: 9in; background: %(INK)s; color: %(PAPER)s; position: relative; overflow: hidden; break-after: page; font-family: 'LIT'; }
.frame { position: absolute; left: 0.32in; right: 0.32in; top: 0.32in; bottom: 0.32in; border: 0.6pt solid %(GOLD)s; }
.lab { position: absolute; left: 0.75in; right: 0.75in; top: 0.85in; font: 600 7.6pt 'LIT'; letter-spacing: 0.3em; text-transform: uppercase; color: %(GOLD)s; }
.t { position: absolute; left: 0.72in; right: 0.5in; top: 2.25in; font: 700 44pt/1.08 'LIT'; color: %(PAPER)s; letter-spacing: -0.01em; }
.rule { position: absolute; left: 0.75in; top: 5.0in; width: 0.9in; height: 1.6pt; background: %(GOLD)s; }
.s { position: absolute; left: 0.75in; right: 0.75in; top: 5.22in; font: italic 400 15pt/1.35 'LIT'; color: %(SOFT)s; }
.a { position: absolute; left: 0.75in; bottom: 1.12in; font: 600 13.5pt 'LIT'; letter-spacing: 0.24em; text-transform: uppercase; color: %(PAPER)s; }
.ar { position: absolute; left: 0.75in; bottom: 0.82in; font: italic 400 9.6pt 'LIT'; color: %(GOLD)s; }
.bk .q { position: absolute; left: 0.75in; right: 0.75in; top: 0.85in; font: 700 15.5pt/1.3 'LIT'; color: %(PAPER)s; }
.bk .qr { position: absolute; left: 0.75in; top: 1.78in; width: 0.9in; height: 1.6pt; background: %(GOLD)s; }
.bk .body { position: absolute; left: 0.75in; right: 0.75in; top: 2.05in; font: 400 10.2pt/1.5 'LIT'; color: #e6e1d6; text-align: left; }
.bk .body p { margin: 0 0 0.6em; }
.bk ul { margin: 0.1em 0 0.7em; padding-left: 1em; }
.bk li { margin: 0 0 0.2em; }
.bk li::marker { color: %(GOLD)s; }
.bk .au { position: absolute; left: 0.75in; right: 0.75in; bottom: 1.15in; border-top: 0.6pt solid %(GOLD)s; padding-top: 0.14in; font: 400 8.8pt/1.5 'LIT'; color: %(SOFT)s; }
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
<div class="rule"></div>
<div class="s">Master the Skills,<br>Land Your Dream Job</div>
<div class="a">Deepak Vishwakarma</div>
<div class="ar">Founder, Parikshaa AI &nbsp;·&nbsp; Mentor to 10,000+ students</div>
</div>"""

BACK = """<div class="cv bk"><div class="frame"></div>
<div class="q">Most interview books hand you answers.<br>This one teaches you how to find them.</div>
<div class="qr"></div>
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
