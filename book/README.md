# Decode Your Coding Interview — launch files

| File | Use |
|---|---|
| `Decode_Your_Coding_Interview_eBook.pdf` | Sell / share as PDF (Topmate, Gumroad, website). Includes front + back cover, clickable Contents, PDF bookmarks. |
| `Decode_Your_Coding_Interview_Print_Interior.pdf` | Print interior (6 × 9 in trade paperback, mirrored margins, fonts embedded). Upload as the manuscript on KDP / Notion Press / Pothi. |
| `Decode_Your_Coding_Interview_Print_Cover_Wrap.pdf` | Full print cover (back + spine + front, 0.125 in bleed). Spine sized for 210 pages (0.473 in) on white paper; regenerate if the page count changes. |
| `Cover_Front.png`, `Cover_Back.png` | 300 dpi cover images for store listings and social posts. |

Before publishing: add an ISBN to the copyright page if your platform gives you one, and re-check the dates in the Preface.

`source/` holds the extracted book content (`blocks.json`, figures) and the scripts that typeset it
(`build.py` → body, `finalize.py` → front matter, cover, contents, merge). Text edits live in the `EDITS` list in `build.py`; paragraph rewrites and heading renames live in `overrides.py`.

`reports/` has the code-testing report (Python blocks checked, C++/Java compile and test results) and the plagiarism and link-check report. `STORIES_TEMPLATE.md` is the form for collecting real student stories.
