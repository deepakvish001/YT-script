# Code check report: coding-interview book (52 code blocks)

Source: `ALL_CODE.txt`. I inferred each problem's exact rules from the
chapter text (`md/book.md`) and checked them there, including what
counts as a deliberate "wrong step".

Toolchain: Python 3.13.18, g++ 13.3.0, javac/java 21.0.13 (`--release 17`).

## Summary

| Status | Count | Blocks |
|---|---|---|
| PASS | 17 | 530, 606, 615, 695, 718, 903, 924, 981, 1109, 1113, 1204, 1208, 1210, 1217, 1243, 1368, 1471 |
| FAIL (genuine bug) | 4 | 569, 768, 1477, 1513 |
| PARTIAL-BY-DESIGN | 31 | all others (example I/O text, stubs, pseudocode, fragments, intentional wrong steps) |

The Python harness ran 307 checks: each book example and the printed
"This will output" comments, edge cases, and 1,500 to 3,000 random
inputs per function, compared against independent reference solutions.
All results matched expectations, and every fix in `fixes.json` was
re-run and passes.

## Block-by-block

| Block | Chapter | Status | What is wrong | Fix summary |
|---|---|---|---|---|
| 420 | Two Sum | PARTIAL-BY-DESIGN | Problem example (text, not code). All implementations return `[1, 3]` as stated. | - |
| 435 | Two Sum | PARTIAL-BY-DESIGN | JS-style signature sketch. | - |
| 530 | Two Sum | PASS | Brute force O(N^2). Correct on examples, duplicates, negatives, zeros, empty, single element and 3,000 random cases. Returns `None` when there is no pair. | - |
| 569 | Two Sum | **FAIL** | `numbers.sort(key=comparisonFunction)` raises `TypeError` in Python 3: `key` takes a one-argument function, and this comparator takes two. The block never reaches the printed `[0, 1]`. The comparator also uses `<=`, so equal numbers return -1 (inconsistent) and `else: return 0` is unreachable. The loss of the original indices is not a bug: the chapter shows it on purpose ("However, this is the wrong answer!"), and the fix keeps it. | Add `from functools import cmp_to_key`, call `numbers.sort(key=cmp_to_key(comparisonFunction))`, and change `<=` to `<`. The example now prints `[0, 1]`. |
| 606 | Two Sum | PASS | Hash table, O(N). The example prints `[0, 1]`. All tests pass. | - |
| 615 | Two Sum | PASS | Final solution. The example prints `[0, 1]`. All tests pass (see note 5). | - |
| 637 | Missing Numbers | PARTIAL-BY-DESIGN | Problem example. Confirmed `[2,5,4,5,2]` gives `[1,3]`. | - |
| 695 | Missing Numbers | PASS | Set solution. Correct on every valid input, and the example prints `[3, 5]` as commented. However, the example input `[4, 2, 7, 1, 6]` breaks the chapter's own rule `1 <= array[i] <= n` (7 and 6 are greater than n = 5). See recommendation R1. | - |
| 716 | Missing Numbers | PARTIAL-BY-DESIGN | Example data (`numbers = [1,2,2]`). | - |
| 718 | Missing Numbers | PASS | Illustration loop; prints 1 2 3. | - |
| 750 | Missing Numbers | PARTIAL-BY-DESIGN | Example data (`numbers = [1,2,2]`). | - |
| 768 | Missing Numbers | **FAIL** (example usage) | The function itself is correct: it passed all chapter examples, empty input and 3,000 random valid inputs. The example `numbers = [2, 3, 1, 8, 2, 3]` contains 8 in a 6-element array, so `numbers[currentNumber - 1]` raises `IndexError`. The comment's `[4, 5, 6, 7]` is also impossible for n = 6. (The function changes the input list in place, which is intended for O(1) space.) | Example becomes `[2, 3, 1, 6, 2, 3]` and the comment becomes `# This will output [4, 5]` (verified). |
| 856 | Obstacle Grid | PARTIAL-BY-DESIGN | Example matrix. `matrix =` alone on a line is not valid Python, which is fine for an illustration (see R3). | - |
| 867 | Obstacle Grid | PARTIAL-BY-DESIGN | Pseudocode (`// we get this from input`). | - |
| 889 | Obstacle Grid | PARTIAL-BY-DESIGN | Fragment (`return` outside a function). | - |
| 891 | Obstacle Grid | PARTIAL-BY-DESIGN | Fragment. | - |
| 893 | Obstacle Grid | PARTIAL-BY-DESIGN | Fragment. | - |
| 895 | Obstacle Grid | PARTIAL-BY-DESIGN | Intermediate step: the helper does not return yet, so the function returns `None`. | - |
| 899 | Obstacle Grid | PARTIAL-BY-DESIGN | Fragment. | - |
| 903 | Obstacle Grid | PASS | Brute-force recursion. Correct on `[]` and `[[]]` (both return 1, the chapter's stated choice), `[[1]]` gives 0, example 4 gives 4, blocked start or end gives 0, single row or column, and 1,500 random grids up to 6x6. | - |
| 910 | Obstacle Grid | PARTIAL-BY-DESIGN | Fragment. | - |
| 920 | Obstacle Grid | PARTIAL-BY-DESIGN | Generic memoization pseudocode (`do_some_math` is undefined). | - |
| 924 | Obstacle Grid | PASS | Final memoized solution. Same cases plus 1,500 random grids up to 12x12, a 60x60 empty grid (a 35-digit result) and an 80x80 random grid, all matching dynamic programming. Note: recursion depth is about rows + columns, so a 600x600 grid hits Python's recursion limit. That is a Python limit, not a logic bug. | - |
| 943 | Rotate List | PARTIAL-BY-DESIGN | Example; verified. | - |
| 945 | Rotate List | PARTIAL-BY-DESIGN | Example; verified. | - |
| 947 | Rotate List | PARTIAL-BY-DESIGN | Example; verified. | - |
| 981 | Rotate List | PASS | `ListNode` definition (defaults `value=0`, `next=None`). | - |
| 1109 | Rotate List | PASS | Book examples, empty list, single node, `k = 0`, `k = n`, `k > n`, and 3,000 random lists and k values. Also checked that no cycle is left behind. | - |
| 1113 | Rotate List | PASS | Final solution; same tests. | - |
| 1146 | No Repeating Characters | PARTIAL-BY-DESIGN | Example; final code returns 3. | - |
| 1148 | No Repeating Characters | PARTIAL-BY-DESIGN | Example; final code returns 2. | - |
| 1204 | No Repeating Characters | PASS | Helper `has_no_repeating_characters`. | - |
| 1208 | No Repeating Characters | PASS | Reports all substrings in order; empty string reports none. (The comment says `startIndex`, but the variable is `start_index`, which is cosmetic.) | - |
| 1210 | No Repeating Characters | PASS | Run together with 1204 and 1208. 15 fixed cases plus 3,000 random strings. | - |
| 1217 | No Repeating Characters | PASS | O(N^3) brute force; same tests. | - |
| 1228 | No Repeating Characters | PARTIAL-BY-DESIGN | Intentionally wrong step: the chapter says it fails on `"abcad"` (3 instead of 4), and that was confirmed. It is right on both book examples and wrong on 244 of 3,000 random strings, as the text implies. | - |
| 1243 | No Repeating Characters | PASS | Final solution. Includes `"abba"`, `"dvdf"`, `"tmmzuxt"`, spaces and Unicode, plus 3,000 random strings. | - |
| 1260 | Point To Next | PARTIAL-BY-DESIGN | `TreeNode` declaration from the problem statement, in Java syntax. It compiles with `javac`. | - |
| 1281 | Point To Next | PARTIAL-BY-DESIGN | Stub. | - |
| 1329 | Point To Next | PARTIAL-BY-DESIGN | First step (root only). | - |
| 1338 | Point To Next | PARTIAL-BY-DESIGN | Recursion without a base case (`AttributeError` on a real tree). | - |
| 1348 | Point To Next | PARTIAL-BY-DESIGN | The text calls it buggy (`root` is lost after the loop). | - |
| 1350 | Point To Next | PARTIAL-BY-DESIGN | The text calls it buggy (node 5 is not linked to node 6). | - |
| 1364 | Point To Next | PARTIAL-BY-DESIGN | Labelled "final pseudocode". It has no null or leaf base cases; those are added in 1368. | - |
| 1368 | Point To Next | PASS | `None` root, and perfect trees of depth 0 to 10 (1 to 2,047 nodes). Every level's `next` chain is correct, the root is returned and the shape is unchanged. | - |
| 1401 | Jump Game | PARTIAL-BY-DESIGN | Example; verified `True`. | - |
| 1403 | Jump Game | PARTIAL-BY-DESIGN | Example; verified `False`. | - |
| 1415 | Jump Game | PARTIAL-BY-DESIGN | Stub. | - |
| 1471 | Jump Game | PASS | Backtracking. `[]` gives True (chapter's choice), `[0]` gives True, `[0,1,2,3]` gives False, plus 3,000 random arrays up to length 10. | - |
| 1477 | Jump Game | **FAIL** | `jump_game([])` raises `IndexError`: `visited` is empty, and `jump_game_helper` reads `visited[0]` first. The empty-array guard from 1471 was dropped, but the chapter says an empty array returns `true`. All other tests pass. (The `index >= len(numbers)` check is unreachable, because jumps grow by 1 and stop at the last index. It is harmless.) | Add `if len(numbers) == 0: return True` at the top of `jump_game`. |
| 1508 | Jump Game | PARTIAL-BY-DESIGN | Labelled "pseudocode" (no `def`). Wrapped in a function, its logic passes everything. | - |
| 1513 | Jump Game | **FAIL** | This is the "Final code for the solution", but it has no `def jump_game(numbers):` header, so as printed it is a `SyntaxError: 'return' outside function`. The header is missing from the extracted book text too; check the PDF page (about p. 118). Once wrapped, the logic passes all cases, 3,000 random arrays and 100,000 ones. | Add `def jump_game(numbers):` and indent the body. |

`fixes.json` contains the full corrected code for exactly these 4 blocks:
569, 768, 1477 and 1513. Each fix was built by exact string
replacement on the original, so every other character matches the
book. `py_tests/make_fixes.py` regenerates the file.

## Recommended edits (not bugs, so not in fixes.json)

- **R1 (block 695).** The example input breaks the problem's constraint.
  Change `numbers = [4, 2, 7, 1, 6]` to `numbers = [4, 2, 2, 1, 4]`.
  The output stays `[3, 5]` (verified).
- **R2 (block 569).** The text right after this block says "However, this
  is the wrong answer!", but `[2, 7, 11, 15]` is already sorted, so `[0, 1]`
  is correct. To make the lesson visible, use the chapter's running
  example: `numbers = [-3, 0, 1, 5, 1, 3]`, `target = 4`. With the fix this
  prints `[2, 4]`, while the correct indices are `[2, 5]` (verified).
- **R3 (block 856).** If it should be valid Python, write `matrix = [` on one line.
- **Narrative notes found while cross-checking (outside the code blocks):**
  - In No Repeating Characters, the note says "The Math.max in line 13"
    and describes the `start_index` guard. In the Python that guard is
    `max()` on line 10; line 13 is the `max_length` update.
  - In Point To Next, the reflection cites "Line 2 … Line 21", but the
    Python final code is only 16 lines long, including blank lines.
  - In Point To Next, space is given as O(N). The recursion depth is the
    tree height, so O(log N) is the tight bound.
- **Note 5 (Two Sum).** The running example `[-3,0,1,5,1,3]`, target 4 has
  two valid answers. Brute force returns `[2, 5]` and the hash-table code
  returns `[4, 5]`. Both are correct; the problem statement does not
  promise a unique answer.

## Task 2: C++17 and Java 17 versions

Each version ports the book's final optimal Python solution with the
same algorithm and camelCase names:

| Slug | Python source block | Algorithm |
|---|---|---|
| `two_sum` | 615 | Hash map, O(N) |
| `missing_numbers` | 768 | In-place swaps, O(N) time, O(1) extra space |
| `obstacle_grid` | 924 | Memoized recursion |
| `rotate_list` | 1113 | Length, then `findNodes`, then relink |
| `no_repeating_characters` | 1243 | Sliding window with last-index map |
| `point_to_next` | 1368 | Level walk via `next`, then recurse left |
| `jump_game` | 1513 (fixed) | Greedy `maxIndex` |

Solution files contain only the solution:
`appendix/<slug>.cpp` and `appendix/<slug>.java`.
Harnesses are in `appendix/tests/`, with `run_all.sh`, `check.hpp`,
`Check.java`, `test_<slug>.cpp` and `<Class>Test.java`.

### Compile and test results

Command: `bash appendix/tests/run_all.sh` (log: `appendix/tests/run_all.log`).

- C++: `g++ -std=c++17 -O2 -Wall -Wextra -pedantic -Werror`. Each solution
  file compiles on its own with `-c`, then is linked with its harness. A
  second run uses `-fsanitize=address,undefined`.
- Java: `javac --release 17 -Xlint:all -Werror` on each solution file
  alone, then together with its harness, and run on the JVM.
- Line width: every line in all 14 solution files is at most 70 characters
  (the longest is exactly 70). There are no tabs.

| Slug | C++ (-O2) | C++ (ASan+UBSan) | Java 17 |
|---|---|---|---|
| two_sum | 20,010 checks, 0 failures | 20,010 / 0 | 20,010 / 0 |
| missing_numbers | 20,018 / 0 | 20,018 / 0 | 20,018 / 0 |
| obstacle_grid | 5,011 / 0 | 5,011 / 0 | 5,011 / 0 |
| rotate_list | 20,018 / 0 | 20,018 / 0 | 20,018 / 0 |
| no_repeating_characters | 20,013 / 0 | 20,013 / 0 | 20,014 / 0 |
| point_to_next | 31 / 0 | 31 / 0 | 31 / 0 |
| jump_game | 20,010 / 0 | 20,010 / 0 | 20,010 / 0 |

**Overall: all 14 files compile without warnings, and every test passes.**

Each test covers the book's examples and the chapter's stated edge
cases: an empty array or list returns true, 1 or an empty result as the
chapter specifies; a null root; a single element; duplicates;
negatives; `k >= n`; and a blocked start or end. Each also runs random
inputs against an independent reference, plus large cases: a 34x34
grid, 1e6-element Jump Game input, and trees up to depth 14.

### Porting notes (behaviour differences from Python, by design)

- **No result.** Python returns `None` when Two Sum has no answer. C++
  returns an empty vector and Java returns `null`.
- **Path counts.** Obstacle Grid uses `long long` / `long`. A 34x34 empty
  grid (7,219,428,434,016,265,740 paths) still fits; 35x35 and larger
  would overflow. Python integers do not overflow.
- **Negative k.** Rotate List assumes non-negative `k`, as the problem
  states. A negative `k` gives a negative `%` in C++ and Java.
- **Integer overflow.** `target - numberOne` (Two Sum) and `i + numbers[i]`
  (Jump Game) assume values stay within `int`.
- **Character units.** No Repeating Characters counts `char`s: bytes in
  C++ and UTF-16 units in Java. That fits the chapter's Extended ASCII
  assumption.
- **Input mutation.** Missing Numbers changes its input in place, as the
  Python does. The C++ version takes a non-const reference.
- **Java file names.** Java files follow the requested slugs. Their classes
  (`TwoSum`, `MissingNumbers`, `ObstacleGrid`, `RotateList`,
  `NoRepeatingCharacters`, `PointToNext`, `JumpGame`, plus `ListNode` and
  `TreeNode`) are package-private, so `javac` accepts the slug file names.
  A reader can also save them as `<ClassName>.java`.
- **Node types.** C++ `ListNode` and `TreeNode` are aggregates with
  default member initializers, e.g. `new ListNode{1, next}` and
  `new TreeNode{5}`. Java versions have a minimal constructor. Rotate
  List's Java `findNodes` returns a small `record NodePair` in place of
  Python's tuple.

## Files

- `REPORT.md`: this report
- `fixes.json`: corrected code for blocks 569, 768, 1477 and 1513
- `py_tests/blocks.py`, `py_tests/make_fixes.py`,
  `py_tests/test_python_blocks.py`; full Python log in `py_tests/results.txt`
- `appendix/{two_sum,missing_numbers,obstacle_grid,rotate_list,no_repeating_characters,point_to_next,jump_game}.{cpp,java}`
- `appendix/tests/`: harnesses, `run_all.sh` and `run_all.log`
