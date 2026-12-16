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
.tgt { position: absolute; top: 1.05in; left: 0.1in; font: 400 9pt 'JetBrains Mono'; color: #ffc845; }
.t { position: absolute; left: 0.58in; right: 0.4in; top: 2.85in; font: 600 46pt/1.0 'EBG'; color: #fbf4e6; }
.t .d { color: #ffc845; }
.rule { position: absolute; left: 0.62in; top: 5.55in; width: 1.1in; height: 3pt; background: #d63a7a; }
.s { position: absolute; left: 0.62in; right: 0.5in; top: 5.75in; font: italic 400 16pt/1.25 'EBG'; color: #9fd3ff; }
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
.bk .au { position: absolute; left: 0.6in; right: 0.6in; bottom: 1.0in; border-top: 0.75pt solid #4a4789; padding-top: 0.14in; font: 400 9.6pt/1.42 'EBG'; color: #cfcbea; text-align: justify; }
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
    front = COVER.replace('<div class="cv">', f'<div class="cv" style="left:{0.125 + 6 + spine}in">', 1)
    spine_txt = '<div class="st"><b>Decode Your Coding Interview</b> &nbsp;·&nbsp; Deepak Vishwakarma</div>' if spine >= 0.3 else ""
    return (f"<html><head><style>{COVER_CSS} @page {{ size: {W}in 9.25in; margin: 0; }}</style></head><body>"
            f'<div class="wrap" style="width:{W}in;height:9.25in">{back}'
            f'<div class="spine" style="left:{6.125}in;width:{spine}in">{spine_txt}<div class="sb"></div></div>{front}</div></body></html>')
