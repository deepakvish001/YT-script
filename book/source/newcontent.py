"""New chapters, practice lists and appendix A. Plain US English, author's voice."""

def P(t): return ("html", f"<p>{t}</p>")
def UL(items): return ("html", '<ul class="d1">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
def OL(items): return ("html", '<ol class="d1">' + "".join(f"<li>{x}</li>" for x in items) + "</ol>")
def H2(t): return ("h2", t)
def H3(t): return ("h3", t)
def NOTE(t): return ("html", f'<div class="note"><p><span class="note-label">Note</span> {t}</p></div>')
def CODE(src): return ("code", src)
def TABLE(head, rows, cls="tbl"):
    h = "".join(f"<th>{c}</th>" for c in head)
    nw = lambda c: f'<span style="white-space:nowrap">{c}</span>' if c.startswith("O(") and len(c) < 22 else c
    r = "".join("<tr>" + "".join(f"<td>{nw(c)}</td>" for c in row) + "</tr>" for row in rows)
    return ("html", f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>')
B = lambda t: f"<strong>{t}</strong>"

CONSTRAINTS = TABLE(["Input size (n)", "Usually fine", "Typical approach"], [
    ["up to 10", "O(n!)", "try every permutation"],
    ["up to 20", "O(2<sup>n</sup>)", "try every subset, backtracking"],
    ["up to 500", "O(n<sup>3</sup>)", "three nested loops, some DP"],
    ["up to 5,000", "O(n<sup>2</sup>)", "two nested loops, 2-D DP"],
    ["up to 10<sup>6</sup>", "O(n log n)", "sorting, heaps, binary search"],
    ["above 10<sup>6</sup>", "O(n) or O(log n)", "one pass, hashing, math"],
])

# ------------------------------------------------------------------ Chapter: OA
CH_OA = {"title": "Campus Placements and Online Assessments", "body": [
    P("For most students in India, the first technical round is not an interview at all. It is an online assessment, or OA: a timed coding test taken on a platform such as HackerRank, HackerEarth or Mercer Mettl. In many placement drives the OA decides who gets an interview, so it deserves its own preparation."),
    P("I have spent years on the other side of these tests. I have written problems for HackerEarth and Unstop, and at Parikshaa AI I build the platform that colleges use to run proctored coding tests. This chapter is what I wish every student knew before sitting one."),
    H2("How a Placement Drive Works"),
    P("Every college and company runs things a little differently, but most drives follow the same pattern:"),
    OL([B("Registration and eligibility.") + " Companies set criteria such as a minimum CGPA or no active backlogs. Read them carefully before you apply.",
        B("Pre-placement talk.") + " The company explains the role, the package and the selection process. Take notes; interviewers notice when you know what they do.",
        B("Online assessment.") + " Usually aptitude, CS fundamentals and coding, or coding alone for product companies.",
        B("Technical interviews.") + " One to three rounds of problem-solving, projects and fundamentals.",
        B("HR interview.") + " Communication, attitude and fit. @@CH[Behavioral and HR Interviews]@@ covers it.",
        B("Offer.") + " Often announced the same day or within a few days."]),
    P("Off-campus hiring follows a similar sequence, except that you apply through a careers page, a referral or a hiring platform, and the OA link arrives by email."),
    H2("What an Online Assessment Looks Like"),
    P("Mass recruiters often combine aptitude, verbal ability and one or two easier coding questions. Product companies usually give two or three coding problems of easy to medium difficulty in 60 to 120 minutes, sometimes with multiple-choice questions on operating systems, databases, networks and object-oriented programming."),
    P("A few things are different from LeetCode-style practice:"),
    UL([B("Hidden test cases.") + " You see one or two sample cases. Your code is judged on many more that you never see, including large inputs and edge cases.",
        B("Partial scoring.") + " Many platforms award marks for each test case passed. A brute-force solution that passes half the cases is worth far more than an optimal idea you could not finish.",
        B("Full programs.") + " You often read from standard input and print to standard output yourself, instead of filling in a function.",
        B("Strict limits.") + " Each test case has a time limit, typically one or two seconds, and a memory limit."]),
    H2("Read the Constraints First"),
    P("The constraints tell you which time complexity will pass. As a rough rule, a typical judge handles somewhere around 10<sup>7</sup> to 10<sup>8</sup> simple operations per second. Use this table to decide, before you write code, whether your idea is fast enough:"),
    CONSTRAINTS,
    P("If n can be 10<sup>5</sup>, an O(n<sup>2</sup>) solution performs about 10<sup>10</sup> operations and will time out. You need O(n log n) or better. This one habit saves more OA marks than any trick."),
    H2("Input, Output and Overflow"),
    UL([B("Match the format exactly.") + " Extra spaces, missing newlines or debug prints can turn a correct answer into a wrong one.",
        B("Use fast input for large data.") + " In C++, add <code>ios::sync_with_stdio(false); cin.tie(nullptr);</code> at the start of <code>main</code>. In Java, use <code>BufferedReader</code> instead of <code>Scanner</code>. In Python, read with <code>sys.stdin</code>.",
        B("Watch for overflow.") + " A 32-bit integer holds values up to about 2.1 &times; 10<sup>9</sup>. Sums and products of large inputs need <code>long long</code> in C++ or <code>long</code> in Java.",
        B("Test the edges yourself.") + " Empty input, a single element, all equal values, the largest allowed n."]),
    H2("A Strategy for the Test Itself"),
    OL([B("Read every question first.") + " Spend the first five minutes reading all problems and their constraints.",
        B("Start with the easiest.") + " A quick full score builds confidence and secures marks.",
        B("Use the four steps.") + " Understanding the problem still comes first, even under time pressure. Work through the sample by hand before coding.",
        B("Bank partial marks.") + " If the optimal solution is not coming, submit a correct brute force, then try to improve it.",
        B("Keep an eye on the clock.") + " If you are stuck on one problem for twenty minutes with no progress, move on and come back."]),
    H2("How Proctoring Works"),
    P("Most OAs today are proctored. Having built these systems, I can tell you what they usually watch:"),
    UL([B("Webcam.") + " Whether your face is visible, whether another person appears, whether you keep looking away from the screen.",
        B("Browser activity.") + " Switching tabs, leaving full-screen mode, or the window losing focus is logged with a timestamp.",
        B("Copy and paste.") + " Pasting large blocks of code is flagged, and on many platforms disabled.",
        B("Code similarity.") + " Submissions are compared with each other and with known online solutions. Two candidates with near-identical code are both flagged."]),
    P("Flags usually go to a human reviewer rather than rejecting you automatically, but there is no reason to give them anything to review. Sit in a quiet, well-lit room, close every other application, keep your phone away, use a stable internet connection, and read the test instructions before you start."),
    NOTE("Never try to beat the proctoring. Plagiarism detection is very good at spotting copied code, even after variables are renamed, and a flagged test can cost you the whole drive."),
    H2("Preparing for Placement Season"),
    P("Start four to six weeks before your first OA:"),
    UL(["Take part in timed contests, such as LeetCode weekly contests or Codeforces rounds, at least once a week.",
        "Solve some problems on HackerRank or HackerEarth so you are comfortable reading input and printing output yourself.",
        "Revise CS fundamentals: operating systems, DBMS, computer networks and OOP, using the flashcard method from @@CH[Getting to Know the Terminology]@@.",
        "Take at least two full mock tests under real conditions: webcam on, no music, timer running."]),
]}

# ------------------------------------------------------------------ Chapter: URL shortener
B62 = '''ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

def encode_base62(number):
    if number == 0:
        return ALPHABET[0]
    digits = []
    while number > 0:
        number, remainder = divmod(number, 62)
        digits.append(ALPHABET[remainder])
    return "".join(reversed(digits))

print(encode_base62(125))      # 21
print(encode_base62(10 ** 9))  # 15FTGg'''

CH_URL = {"title": "Designing a URL Shortener", "body": [
    P("The Twitter example in the previous chapters focused on a mobile app. Backend interviews more often ask you to design a service. A URL shortener, like bit.ly, is one of the most common warm-up questions, and it is small enough to walk through completely using the same four steps."),
    H2("Step 1: Understand the Problem"),
    P("Start by asking questions instead of drawing boxes:"),
    UL(["Do users only shorten and open links, or do they also need custom aliases, expiry dates and click analytics?",
        "How many new links per month? How many clicks?",
        "Can two people who shorten the same long URL get the same short link?",
        "How short should the link be, and which characters are allowed?"]),
    P("For this example, assume 100 million new links per month, about 100 clicks for every link created, links that never expire by default, and optional custom aliases. Redirects must be fast and the service must stay available."),
    H2("Back-of-the-Envelope Estimates"),
    UL([B("Writes:") + " 100 million per month is about 100,000,000 &divide; 2,600,000 seconds &asymp; 40 new links per second.",
        B("Reads:") + " at 100 reads per write, about 4,000 redirects per second, with peaks several times higher.",
        B("Storage:") + " over five years, 100 million &times; 12 &times; 5 = 6 billion links. At roughly 500 bytes each, that is about 3 TB.",
        B("Key length:") + " with 62 characters (a&ndash;z, A&ndash;Z, 0&ndash;9), 7 characters give 62<sup>7</sup> &asymp; 3.5 trillion combinations, far more than 6 billion."]),
    P("The numbers tell you the shape of the system: it is read-heavy, the data fits easily on a few machines, and the hard parts are fast lookups and generating unique keys."),
    H2("Step 2: Devise a Plan"),
    H3("API"),
    UL(["<code>POST /urls</code> with a long URL and an optional alias returns the short URL.",
        "<code>GET /{code}</code> redirects to the long URL."]),
    P("For the redirect, a 301 (permanent) response lets browsers cache it, which reduces load but hides repeat clicks from your analytics. A 302 (temporary) response sends every click through your servers, so you can count them. Mention the trade-off and pick one based on the requirements."),
    H3("Data Model"),
    P("One main table is enough: <code>code</code> (primary key), <code>long_url</code>, <code>created_at</code>, <code>expires_at</code> and <code>user_id</code>. Every read is a lookup by key, so a key-value store or a SQL table indexed on <code>code</code> both work."),
    H3("Generating the Short Code"),
    P(B("Option 1: hash the URL.") + " Take the first 7 characters of an MD5 or SHA-256 hash of the long URL. It is simple, but different URLs can produce the same 7 characters, so you must check for collisions and retry."),
    P(B("Option 2: a counter encoded in base 62.") + " Give every new link a unique number and convert it to base 62. There are no collisions, but codes are predictable, and on many servers you need a way to hand out unique numbers. A common answer is to give each server its own block of IDs, for example one million at a time, from a central counter."),
    CODE(B62),
    H2("Step 3: Carry Out the Plan"),
    P("The design has four layers:"),
    OL([B("Load balancer") + " spreads requests across application servers.",
        B("Stateless application servers") + " handle the API. Because they keep no state, you can add more as traffic grows.",
        B("Cache") + " such as Redis keeps popular codes in memory. A small share of links usually gets most of the clicks, so even a modest cache serves most redirects.",
        B("Database") + " stores every link and is the source of truth."]),
    P("On a redirect, the server checks the cache, falls back to the database on a miss, stores the result in the cache and returns the redirect. On a write, it gets a new ID, encodes it, saves the row and returns the short URL. If a custom alias is requested, it first checks that the alias is free."),
    H2("Step 4: Look Back"),
    UL([B("Single points of failure.") + " A central ID counter is one. Handing out ID blocks means a server can keep working for a while even if the counter is down, and the counter itself can be replicated.",
        B("Scaling the database.") + " Shard by code when one machine is no longer enough. Lookups by code then go to exactly one shard.",
        B("Analytics without slowing redirects.") + " Write click events to a message queue and process them in the background.",
        B("Abuse.") + " Rate-limit link creation and check new URLs against lists of known malicious sites.",
        B("Expiry.") + " A background job can delete expired links and remove them from the cache."]),
    P("You will not cover all of this in 45 minutes, and you do not need to. What interviewers look for is that you clarify the problem, size it with numbers, propose a simple design, and then improve it while explaining the trade-offs."),
]}

# ------------------------------------------------------------------ Chapter: HR
STAR_EX = [
    B("Situation:") + " In my third year, our team of four was building a library management app for a college project, with two weeks left before the demo.",
    B("Task:") + " I was responsible for the backend, and our login system kept failing for about one in five users.",
    B("Action:") + " I wrote a small script to reproduce the failure, found that passwords with special characters were being encoded twice, fixed the encoding, and added tests for those cases. I also set up a shared checklist so the team tested every feature before merging.",
    B("Result:") + " Login failures dropped to zero, we finished two days early, and our project was selected for the department showcase. I learned to reproduce a bug reliably before trying to fix it.",
]

CH_HR = {"title": "Behavioral and HR Interviews", "body": [
    P("Technical rounds decide whether you can do the job. Behavioral and HR rounds decide whether the company wants you on the team. Strong candidates lose offers here more often than they expect, usually because they treated this round as a formality."),
    H2("What Interviewers Are Looking For"),
    UL(["Clear communication: can you explain things simply?",
        "Ownership: do you take responsibility for your work and your mistakes?",
        "Teamwork: how do you handle disagreement and pressure?",
        "Learning: what do you do after a failure?",
        "Motivation: why this role and this company?",
        "Honesty: does what you say match your resume?"]),
    H2("The STAR Method"),
    P("Most behavioral questions start with \"Tell me about a time when...\". Answer them with STAR: " + B("Situation") + ", " + B("Task") + ", " + B("Action") + " and " + B("Result") + ". Spend most of your time on the action, and always end with the result and what you learned."),
    P("Here is an example answer to \"Tell me about a time you solved a difficult problem\":"),
    ("html", '<div class="note">' + "".join(f"<p>{x}</p>" for x in STAR_EX) + "</div>"),
    P("The answer is specific, it says \"I\" rather than \"we\" when describing the candidate's own work, and it ends with a measurable result and a lesson."),
    H2("Build a Story Bank"),
    P("Before placement season, write down six to eight short stories from your projects, internships, competitions or college life. Make sure they cover:"),
    UL(["a hard technical problem you solved",
        "a failure or mistake, and what you changed afterwards",
        "a disagreement with a teammate",
        "a time you led something or took initiative",
        "learning something new quickly",
        "the project you are most proud of"]),
    P("One good story can answer several questions. Practice telling each one in under two minutes."),
    H2("Common HR Questions in Placements"),
    UL([B("Tell me about yourself.") + " Use present, past, future: what you are doing now, what you have done that is relevant, and why this role is the next step. Keep it under 90 seconds and do not repeat your whole resume.",
        B("Why should we hire you?") + " Connect two or three of your strengths to what the role needs, with one piece of evidence for each.",
        B("Why this company?") + " Mention something specific from their products, engineering blog or the pre-placement talk.",
        B("What are your strengths and weaknesses?") + " Choose a real weakness and say what you are doing about it.",
        B("Where do you see yourself in five years?") + " Talk about the skills and responsibility you want to grow into, not a job title at another company.",
        B("Are you willing to relocate or work in shifts?") + " Answer honestly. If you have constraints, say so politely now rather than after joining.",
        B("Are you comfortable with the service agreement?") + " Some companies ask freshers to sign a bond. Read the terms before the interview and answer clearly.",
        B("Do you have any other offers?") + " Be honest. You do not have to share details you are not comfortable sharing.",
        B("Do you have any questions for us?") + " Always ask one or two, for example about the team's first projects for new joiners or how they support learning."]),
    H2("Talking About Setbacks"),
    P("You may be asked about a low score, a gap year, a backlog or an offer that fell through. State what happened in one or two sentences, without blaming anyone, then spend the rest of the answer on what you did next and what you learned. Interviewers care far more about how you responded than about the setback itself."),
    H2("Mistakes to Avoid"),
    UL(["Reciting memorized answers word for word.",
        "Speaking badly about a previous college, company, teacher or teammate.",
        "Claiming skills on your resume that you cannot discuss in depth. Interviewers will ask.",
        "One-line answers with no example.",
        "Having no questions at the end."]),
    NOTE("Some companies publish the values they hire for. Amazon, for example, publishes its Leadership Principles, and its behavioral questions map to them. Read these before the interview and prepare a story for each."),
]}

# ------------------------------------------------------------------ Practice lists (LeetCode)
PRACTICE = {
    "Two Sum": [("1", "Two Sum", "Easy"), ("167", "Two Sum II &ndash; Input Array Is Sorted", "Medium"), ("15", "3Sum", "Medium"), ("653", "Two Sum IV &ndash; Input Is a BST", "Easy"), ("560", "Subarray Sum Equals K", "Medium")],
    "Missing Numbers": [("448", "Find All Numbers Disappeared in an Array", "Easy"), ("268", "Missing Number", "Easy"), ("442", "Find All Duplicates in an Array", "Medium"), ("287", "Find the Duplicate Number", "Medium"), ("41", "First Missing Positive", "Hard")],
    "Obstacle Grid": [("63", "Unique Paths II", "Medium"), ("62", "Unique Paths", "Medium"), ("64", "Minimum Path Sum", "Medium"), ("120", "Triangle", "Medium"), ("980", "Unique Paths III", "Hard")],
    "Rotate List": [("61", "Rotate List", "Medium"), ("189", "Rotate Array", "Medium"), ("19", "Remove Nth Node From End of List", "Medium"), ("876", "Middle of the Linked List", "Easy"), ("206", "Reverse Linked List", "Easy")],
    "No Repeating Characters": [("3", "Longest Substring Without Repeating Characters", "Medium"), ("424", "Longest Repeating Character Replacement", "Medium"), ("438", "Find All Anagrams in a String", "Medium"), ("567", "Permutation in String", "Medium"), ("76", "Minimum Window Substring", "Hard")],
    "Point To Next": [("116", "Populating Next Right Pointers in Each Node", "Medium"), ("117", "Populating Next Right Pointers in Each Node II", "Medium"), ("102", "Binary Tree Level Order Traversal", "Medium"), ("199", "Binary Tree Right Side View", "Medium"), ("103", "Binary Tree Zigzag Level Order Traversal", "Medium")],
    "Jump Game": [("55", "Jump Game", "Medium"), ("45", "Jump Game II", "Medium"), ("1306", "Jump Game III", "Medium"), ("1345", "Jump Game IV", "Hard"), ("403", "Frog Jump", "Hard")],
}
PRACTICE_INTRO = "Solve these on LeetCode using the four steps. The first one is this chapter's problem in LeetCode's wording; solve it again from a blank page a week from now. The others use the same idea in a new setting."

# ------------------------------------------------------------------ Appendix A: cheat sheets
APPENDIX_A = [
    H2("Data Structures at a Glance"),
    TABLE(["Structure", "Access", "Search", "Insert", "Delete"], [
        ["Array (dynamic)", "O(1)", "O(n)", "O(1)* at end, O(n) elsewhere", "O(n)"],
        ["Linked list", "O(n)", "O(n)", "O(1) at head", "O(1) given the node"],
        ["Hash table", "&ndash;", "O(1) avg", "O(1) avg", "O(1) avg"],
        ["Balanced BST", "O(log n)", "O(log n)", "O(log n)", "O(log n)"],
        ["Binary heap", "O(1) min/max", "O(n)", "O(log n)", "O(log n)"],
        ["Stack / queue", "top/front O(1)", "O(n)", "O(1)", "O(1)"],
        ["Trie", "&ndash;", "O(L)", "O(L)", "O(L)"],
    ]),
    P("* amortized. A hash table's worst case is O(n) when many keys collide. L is the length of the word."),
    H2("Sorting Algorithms"),
    TABLE(["Algorithm", "Best", "Average", "Worst", "Extra space", "Stable"], [
        ["Merge sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "Yes"],
        ["Quick sort", "O(n log n)", "O(n log n)", "O(n<sup>2</sup>)", "O(log n)", "No"],
        ["Heap sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(1)", "No"],
        ["Insertion sort", "O(n)", "O(n<sup>2</sup>)", "O(n<sup>2</sup>)", "O(1)", "Yes"],
        ["Counting sort", "O(n + k)", "O(n + k)", "O(n + k)", "O(k)", "Yes"],
    ]),
    H2("Constraints and Complexity"),
    CONSTRAINTS,
    H2("Recognizing the Pattern"),
    TABLE(["If the problem has...", "Think about..."], [
        ["a sorted array, or pairs that sum to a target", "two pointers, binary search"],
        ["a contiguous subarray or substring with a condition", "sliding window"],
        ["\"have I seen this value before?\"", "hash set or hash map"],
        ["numbers in the range 1 to n", "using indices as markers, cyclic sort"],
        ["counting ways or finding a min/max cost with overlapping subproblems", "dynamic programming, memoization"],
        ["\"can I reach the end?\" with greedy choices", "greedy, tracking the farthest reach"],
        ["all combinations, subsets or permutations", "backtracking"],
        ["shortest path in an unweighted graph or grid", "breadth-first search"],
        ["connectivity, cycles or exploring every path", "depth-first search, union-find"],
        ["the k largest, k smallest or a running median", "heap"],
        ["a linked list cycle or middle node", "fast and slow pointers"],
        ["overlapping intervals", "sort by start, then merge"],
        ["a tree processed level by level", "BFS with a queue, or next pointers"],
    ]),
    H2("A 30-Day Study Plan"),
    P("Every day: two new problems using the four steps, one or two repeats from your spaced-repetition list, and 15 minutes of flashcards."),
    TABLE(["Days", "Focus", "Worked problems in this book"], [
        ["1&ndash;7", "Arrays, strings, hashing, Big-O", "Two Sum, Missing Numbers"],
        ["8&ndash;14", "Two pointers, sliding window, linked lists", "Rotate List, No Repeating Characters"],
        ["15&ndash;21", "Trees, BFS, DFS, recursion", "Point To Next"],
        ["22&ndash;26", "Dynamic programming and greedy", "Obstacle Grid, Jump Game"],
        ["27&ndash;30", "Mock interviews, one system design, HR stories", "Redo any problem you failed"],
    ]),
]
