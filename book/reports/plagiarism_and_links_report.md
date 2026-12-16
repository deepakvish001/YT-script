# Pre-publication check: plagiarism spot-check and resource links

Checked on 2026-12-16 against `build/main.txt` (book text).
Web queries used only book sentences and resource names. No author details were sent.

---

## Task 1: Plagiarism spot-check

### Verdict

**I found no public web page that contains the book's explanatory prose.** That covers:
- the step-by-step walkthroughs, "Note" boxes and reflections in Part III (all seven problems),
- the system design chapters in Part IV,
- the Example Practice Schedule,
- the introductions to the Interview Cake and Grokking lists.

I did find **short, verbatim or near-verbatim borrowings in the problem statements**, plus one Wikipedia definition. They are listed below. They are small, but they should be attributed or reworded.

**Limits of this check.** The WebSearch tool does not enforce exact-phrase matching. I could not query Bing, DuckDuckGo, Brave or Mojeek directly (CAPTCHA or 403 for automated queries) or the Wayback Machine (429 or blocked). Paywalled courses (Educative, Design Gurus), print books and Kindle text are not searchable this way. So "no match" means *not found on the indexed public web*, not proof of originality. For full coverage, run the manuscript through a commercial checker such as iThenticate or Copyleaks.

### Matches found (verified by opening the page)

| # | Book location | Matching public text | Overlap | Original source? |
|---|---|---|---|---|
| 1 | Ch. 10 *Rotate List*, problem statement: "Given a linked list, rotate the list to the right by k places, where k is non-negative." | LeetCode #61 (older wording), mirrored at https://pkg.go.dev/github.com/openset/leetcode@v1.6.3/problems/rotate-list | 1 sentence, verbatim | Yes: LeetCode problem 61, https://leetcode.com/problems/rotate-list/ (current wording is "Given the head of a linked list…") |
| 2 | Ch. 11 *No Repeating Characters*, statement: "Given a string, find the length of the longest substring without repeating characters." | LeetCode #3 (older wording), mirrored at https://pkg.go.dev/github.com/openset/leetcode@v1.6.3/problems/longest-substring-without-repeating-characters | 1 sentence, verbatim | Yes: LeetCode problem 3 |
| 3 | Ch. 8 *Missing Numbers*, statement: "Given an array of integers where 1 ≤ array[i] ≤ array.length, some elements appear twice, and others appear once. Find all the elements of [1, array.length] inclusive that do not appear in this array." | LeetCode #448 (older wording): "Given an array of integers where 1 ≤ a[i] ≤ n (n = size of array), some elements appear twice and others appear once. Find all the elements of [1, n] inclusive that do not appear in this array." Mirrored at https://twchen.gitbook.io/leetcode/array/find-all-numbers-disappeared-in-an-array | 2 sentences, near-verbatim (only `n` is replaced by `array.length`) | Yes: LeetCode problem 448 |
| 4 | Ch. 12 *Point To Next*, footnote: "A perfect binary tree is a binary tree in which all interior nodes have two children and all leaves have the same depth or same level." | Wikipedia, "Binary tree": https://en.wikipedia.org/wiki/Binary_tree | 1 sentence, verbatim | Yes: Wikipedia (CC BY-SA, so it needs attribution or a rewrite) |
| 5 | Ch. 12 *Point To Next*, statement ("assigns the next node to next right node. If there is no right node, set the value to NULL") | LeetCode #116, "Populating Next Right Pointers in Each Node" | Close paraphrase, not verbatim | LeetCode problem 116 |
| 6 | Ch. 13 *Jump Game*, statement | LeetCode #55: "Given an array of non-negative integers, you are initially positioned at the first index of the array. Each element in the array represents your maximum jump length at that position. Determine if you are able to reach the last index." (mirrors, e.g. https://pkg.go.dev/github.com/awesee/leetcode@v1.0.0/problems/jump-game) | Paraphrase; shares the clause "You are initially positioned at the first index of the array" and "reach the last index" | LeetCode problem 55 |
| 7 | Ch. 7 *Two Sum* and Ch. 9 *Obstacle Grid*, statements | LeetCode #1 and #63 | Paraphrase only (shared terms such as "top-left corner", "bottom-right corner", "move down or right", "unique paths") | LeetCode problems 1 and 63 |

The worked examples (inputs and outputs) in the book differ from LeetCode's, and none of the walkthrough text after the statements was found online.

**Recommendation.** Reword statements 1–3 and the Wikipedia footnote, or add a one-line credit such as "Adapted from LeetCode problem 61, Rotate List". If the Wikipedia sentence is kept verbatim, it must be attributed (CC BY-SA 4.0).

### Lists in Chapter 20 (factual overlap, low risk)

- **Interview Cake list.** The problem titles and category names ("Array and string manipulation", "Hashing and hash tables", "Greedy algorithms" and so on) are Interview Cake's own (https://www.interviewcake.com/questions). A personal mirror, https://prabhukorivi.github.io/icake/practice.html, has the same titles and categories but no LeetCode equivalents. **I found no page with the book's "Equivalent:" pairings.**
- **Grokking list.** The pattern and problem names are the course's own titles. There is partial overlap with the gist "Grokking the coding interview equivalent leetcode problems" (https://gist.github.com/tykurtz/3548a31f673588c05c89f9ca42067bc4):
  - The Sliding Window sequence is the same, including the unusual pairing Maximum Sum Subarray of Size K → Maximum Subarray, which the gist marks "close enough".
  - Both say Cyclic Sort has no LeetCode equivalent.
  - Many other entries differ, and the gist is a list of URLs rather than prose.

  So this is not a copy, but crediting the gist would cost nothing.

**Side note: accuracy of some Grokking "equivalents"** (better matches per the tykurtz gist; please verify):
- Top 'K' Numbers: the book says Top K Frequent Words. The gist uses Kth Largest Element in an Array.
- Sum of Path Numbers: the book says "no equivalent". The gist uses Sum Root to Leaf Numbers.
- Balanced Parenthesis: the book says "no equivalent". The gist uses Generate Parentheses.
- Path With Given Sequence: the book says Binary Tree Paths. The gist uses "Check If a String Is a Valid Sequence from Root to Leaves Path in a Binary Tree".
- Search in a Sorted Infinite Array: the book says "no equivalent". The gist uses Search in a Sorted Array of Unknown Size.
- Minimum Difference Element: the gist uses Find K Closest Elements with K = 1.
- Minimum Subset Sum Difference: the gist uses Last Stone Weight II.
- All Tasks Scheduling Orders: the book says Course Schedule III, which is a different problem about deadlines. The gist says "Course Schedule II, but return all orders".
- 0/1 Knapsack: the book says Coin Change, but Coin Change is an *unbounded* knapsack problem.

### Phrases and sections searched (no match unless noted)

**Part III:**
1. "It's best not to trust your instincts, and instead, you should go through systematic steps of analyzing the problem" (Two Sum)
2. "Using a system will dramatically reduce the chance of a mistake" (Two Sum)
3. "Notice how simple these questions are. Yet they are so crucial" (Two Sum and Jump Game; extended mode)
4. "the solutions, or bugs, often lay between the little details" (Two Sum)
5. "View this process as a way to feed your brain information" (Two Sum)
6. "identify weaknesses, improve your system, and repeat" + "Iterate, iterate, iterate" (Two Sum)
7. "If the question requires the original order, then sorting, which changes the order, might not be the optimal solution" (Two Sum)
8. "compare first and last numbers trick" (Two Sum)
9. "Take a moment to recognize the shortness of this section" (Two Sum)
10. "Reflection is a great step that allows us to 'chunk' the learnings" (Two Sum)
11. "algorithm solving can be summarized in three steps" (Missing Numbers)
12. "I wish these types of questions wouldn't appear in interviews because they emphasize finding a trick" (Missing Numbers)
13. "Listing all these cases can seem tedious, but this is precisely how computers and algorithms work" (Obstacle Grid)
14. "If you try to handle all the cases all at once, your mind will explode" (Point To Next)
15. "seemingly minor words like max can 'hide' a lot of information" (Jump Game)
16. Section phrase: "Point To Next" + "perfect binary tree" + "start at root". This returned only LeetCode 116 pages.
17. Section phrase: "start at index 0" tactic + Two Sum, Jump Game, Point To Next and Obstacle Grid
18. The set of chapter titles together; the heading set "Understand The Problem / Coming Up With The Solution / Writing The Solution / Testing / Reflection"
19. Problem statements: matches 1–3 and 6 above

**Part IV:**
20. "Treat the system design interview as a task given by a manager"
21. "NetworkController" "CacheController" "FeedViewController"
22. "Logged in vs. logged out experiences" + "Disk space considerations"
23. Pólya four steps + Twitter mobile app + Model/View/Controller; Twitter feed / follow button / search sub-systems

**Practice schedule:**
24. "Study terminology flashcards during your commute" + "Problem A"
25. "Repeat 'Problem A' if you solved it yesterday"

**Lists and resources:**
26. Interview Cake pairings: "Inflight Entertainment"/"Two Sum", "Merging Meeting Times"/"Merge Intervals", "Permutation Palindrome", "Two Egg Problem"
27. Grokking pairings: "Conflicting Appointments"/"Non-overlapping Intervals", "Bitonic Array Maximum"/"Find Peak Element", "Top 'K' Numbers"/"Top K Frequent Words", "0/1 Knapsack"/"Coin Change". These led to the tykurtz gist, which overlaps only partly.
28. The resource-list combination ("Hired In Tech" + "How A Googler Solves Coding Problems" + "Whiteboard Programming Interview" + Interview Cake + Pramp)
29. "Productivity Principles - How To Be Productive". I could not identify this resource; see Task 2.

---

## Task 2: Resource links

Full data is in `links.json`. Statuses come from live HTTP checks on 2026-12-16 plus web search. A 403 page from Cloudflare means the site is up but blocked my automated check.

### Defunct, moved or renamed (action needed)

| Resource | Status | Current URL / replacement | Print suggestion |
|---|---|---|---|
| Palantir, "The Coding Interview" (2011) | **Defunct** | `palantir.com/2011/10/the-coding-interview/` now redirects to `palantir.com/404`. Replacement: Tech Interview Handbook, https://www.techinterviewhandbook.org/coding-interview-techniques/ (or cite a Wayback Machine copy, which I could not verify) | techinterviewhandbook.org |
| Palantir, "How to Ace a Systems Design Interview" (2011) | **Defunct** | `palantir.com/2011/10/how-to-ace-a-systems-design-interview/` now redirects to `palantir.com/404`. Replacement: System Design Primer, https://github.com/donnemartin/system-design-primer, or Hired In Tech System Design | github.com/donnemartin/system-design-primer |
| Hired In Tech (Algorithm Design / System Design / Soft Skills) | **Moved** (site live, migrated) | Old `/classrooms/...` URLs return 404. New pages: https://www.hiredintech.com/algorithms, https://www.hiredintech.com/system-design, https://www.hiredintech.com/soft-skills | hiredintech.com/algorithms (and so on) |
| Pramp | **Moved / renamed** | Since July 2024, new Pramp sessions run on "Aced Practice". Exponent has rebranded as "Aced (formerly Exponent)", and tryexponent.com redirects to aced.io. Current URL: https://www.aced.io/practice | aced.io/practice |
| Grokking the Coding Interview: Patterns for Coding Questions | **Moved / renamed** | The original course moved from Educative to Design Gurus and is now titled "Grokking the Coding Interview Patterns": https://www.designgurus.io/course/grokking-the-coding-interview. The old Educative URL now redirects to Educative's own, different course. | designgurus.io/course/grokking-the-coding-interview |
| Grokking the System Design Interview | **Moved** (now two products with the same name) | The original course is at https://www.designgurus.io/course/grokking-the-system-design-interview. Educative sells a rewritten course at educative.io/courses/grokking-the-system-design-interview. Say which one you mean. | designgurus.io/course/grokking-the-system-design-interview |
| "7 Tips to Ace a Whiteboard Programming Interview" | **Renamed** | Steve Merritt, Medium (2019), now titled "7 tips to ace a programming interview": https://medium.com/@steve_45636/6-tips-to-ace-a-whiteboard-programming-interview-f06c1b378bc6 | Use a redirect or QR code; the URL is long |
| "Learning to Learn" series (University of Arizona) | **Moved** | http://academicaffairs.arizona.edu/learning2learn now redirects to https://academicaffairs.arizona.edu/l2l ("The Learning to Learn Series") | academicaffairs.arizona.edu/l2l |
| CodeSignal | Active, **repositioned** | The homepage is now an enterprise hiring platform. Practice lives at https://codesignal.com/learn | codesignal.com/learn |
| Glassdoor | Active (ownership change) | Legally merged into Indeed, Inc. on 1 July 2026; the brand and reviews continue (Reworked, 24 Jul 2026) | glassdoor.com |
| Clean Code | Active, **new edition** | 2nd edition (Pearson/Addison-Wesley, Sep/Oct 2025): https://www.informit.com/store/clean-code-a-handbook-of-agile-software-craftsmanship-9780135398548 | Cite edition + ISBN 978-0-13-539854-8 |
| The Pragmatic Programmer | Active, **subtitle changed** | The 20th Anniversary Edition (2019) is subtitled "Your Journey to Mastery". The book uses the 1999 subtitle, "From Journeyman to Master". https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/ | pragprog.com/titles/tpp20 |
| "Designing Google Docs" (video) | **Unidentified** | The book gives no channel, and several videos have this name. Name the exact video, or replace it with the written breakdown at https://www.hellointerview.com/learn/system-design/problem-breakdowns/google-docs | — |
| "Productivity Principles - How To Be Productive" (book item; not in the task list) | **Unidentified** | No matching article found | Add author and URL, or drop it |

### Active (no change needed)

- **Cracking the Coding Interview:** crackingthecodinginterview.com (6th edition)
- **Programming Interviews Exposed:** Wiley/Wrox, 4th edition 2018, ISBN 978-1-119-41847-4
- **Introduction to Algorithms (CLRS):** MIT Press, 4th edition 2022, mitpress.mit.edu/9780262046305
- **The Algorithm Design Manual:** algorist.com (3rd edition, Springer 2020)
- **How to Solve It:** press.princeton.edu, ISBN 978-0-691-16407-6
- **How a Googler Solves Coding Problems:** Steve Merritt, Medium, 27 Feb 2019. Medium blocks automated fetches, but the page is indexed.
- **Interview Cake:** interviewcake.com
- **Google "Example Coding/Engineering Interview":** youtu.be/XKu_SEDAykw (Life at Google)
- **Intro to Architecture and Systems Design Interviews:** youtu.be/ZgdS0EUmn70 (Jackson Gabbard, Episode 06)
- **Intro to Behavioral Interviews:** youtu.be/PJKYqLP6MRE (Jackson Gabbard, Episode 07; the official title uses "Behavioural")
- **Anatomy of a System Design Interview:** Fahim ul Haq, dev.to/fahimulhaq/anatomy-of-a-system-design-interview (originally on Hackernoon)
- **Crack the System Design Interview:** tianpan.co/notes/2016-02-13-crack-the-system-design-interview
- **How NOT to Design Netflix in Your 45-Minute System Design Interview:** Fahim ul Haq, on Hackernoon and dev.to
- **Code Complete, 2nd edition:** Microsoft Press, ISBN 978-0-7356-1967-8
- **Peak:** ISBN 978-0-544-45623-5
- **Make It Stick:** hup.harvard.edu/books/9780674729018
- **A Mind for Numbers:** barbaraoakley.com
- **The Brain That Changes Itself:** normandoidge.com
- **The Art of Learning:** joshwaitzkin.com
- **LeetCode Patterns:** seanprashad.com/leetcode-patterns
- **Platforms:** HackerRank, Codeforces, Quora, Quizlet
- **Evernote:** owned by Bending Spoons; the free plan is limited to 50 notes and 1 notebook

**Print tip.** The Medium and dev.to URLs are long. Consider a single landing page or redirect domain owned by the author (for example `<yourdomain>/r/googler`) so links can be fixed after printing without a reprint.

### Sources relied on (main)
- Hired In Tech site migration note: https://www.hiredintech.com/site-migration
- Pramp page ("As of July 2024 … hosted on Aced Practice"): https://www.pramp.com/ ; https://www.aced.io/practice
- Grokking move: https://www.designgurus.io/grokking , https://www.techinterview.org/bootcamp_directory/p/grokking-educative-design-gurus/
- YouTube oEmbed checks for the video IDs XKu_SEDAykw, ZgdS0EUmn70 and PJKYqLP6MRE
- Glassdoor: https://www.reworked.co/employee-experience/glassdoor-folds-into-indeed/
- Clean Code 2nd edition: https://www.pearson.com/en-us/subject-catalog/p/clean-code-a-handbook-of-agile-software-craftsmanship-2nd-edition/P200000013239
- University of Arizona Learning to Learn: https://news.arizona.edu/employee-news/learning-learn-help-your-students-become-better-learners-these-six-tips , https://learncheme.com/student-resources/how-to-study-resources
- Medium articles: https://medium.com/@steve_45636/how-a-googler-solves-coding-problems-ec5d59e73ec5 , https://medium.com/@steve_45636/6-tips-to-ace-a-whiteboard-programming-interview-f06c1b378bc6
- Palantir original URLs (from mirrors): https://massivetechinterview.blogspot.com/2015/06/the-coding-interview-palantir.html , https://massiveprogramming.blogspot.com/2019/06/how-to-ace-systems-design-interview.html
- Plagiarism matches: the pkg.go.dev openset mirrors, the twchen gitbook page, https://en.wikipedia.org/wiki/Binary_tree and https://gist.github.com/tykurtz/3548a31f673588c05c89f9ca42067bc4
