CHEMISTRY 2022 (TERM 2) · mine, year check, advanced sorting, map, close · her decisions 2026-12-28

MODEL: Opus 5.6 for the main session and every reader, start to finish. Pass no model or effort in an Agent call. The boot report and every reader's return name the exact model ID their system prompt shows, or "not visible", never a guess. If it is another model, finish the unit, commit, stop and tell me.

Read CLAUDE.md in full first. It wins over everything here except the decisions this prompt makes.
Work only in this channel: never start a Claude Code session, a scheduled task, a check-in or a wake-up (those bill my plan, not the Duet credit). Never two channels on one vault, never two readers at once. "Stop." = finish the gate step, commit, push, report. "cut it off" = save what is done and stop at once.

MY DECISIONS (record them where the kit records her decisions)
- Chemistry 2022 and Maths 2022 run side by side, one vault each. This replaces the alternation, for 2022 only.
- 2022 is the last year. "Patterns 2022." is my word for this channel: after the year check go straight on to C, D, E and F.
- No packs, no mocks, no predictions here.

0 · START
1. Run the setup (CLAUDE.md §6). The restored vault must have the year checks of B0, 2026, 2025, 2024 and 2023 ticked and no open line that is not DEFERRED. If not, stop and tell me in one line what you found. Use the newest kit, the one in the vault; the pyqkit.py at the repository root is older.
2. Save this prompt word for word as outputs/prompts/CHE-2022-PROMPT.md and commit it. A resumed session reads it first.
3. Two-line boot report, then work.

A · MINE 2022 (Y§2 intake, Y§9, rule card B 6, then the loop of CLAUDE.md §7)
Sources. CHEMISTRY-PYQ-COMP-2022: Chemistry (29).zip = 56/1/1 to 56/5/3 + the main VI paper 56/B/5; CHEMISTRY (28).zip = compartment 56/6/1 to 56/6/3 + the compartment VI paper 56/B/6. CHEMISTRY-MS-2022: Chemistry (31).zip = 16 main schemes; Chemistry (30).zip = 4 compartment schemes. In scope: 20 papers, 20 schemes, no two files with the same sha256.
G1 Identity from the page-1 image, never the file name. The papers print no year and no term: both come from the same-code scheme's header. Main: exam T2, ids T2-2022-5611 to T2-2022-5653 and T2-2022-56B5. Compartment: exam COMPT, ids T2-2022C-5661 to -5663 and T2-2022C-56B6. Report "identified n of 40" from the kit's count.
G2 Series as printed: 56/1 AABB3/1, 56/2 AABB1/2, 56/3 AABB4/3, 56/4 AABB2/4, 56/5 AABB5/5, 56/6 A6BAB/C, 56/B/5 %BAB% (SET-5), 56/B/6 %BAB%/C (SET-4). The series digit does not follow the paper code.
G3 Two compartment schemes carry a wrong label. 56/6/2's scheme prints "56/6/1" on page 3; 56/B/6's scheme (043_56_6_B.pdf) prints "56/6/3" in its footers. Their first answers fit their own papers. A reader confirms it on the images with three questions each and writes the proof into the S5 part file. Same proof for 56/B/5.
G4 No text layer: 56/1/1-3, 56/3/1-3, 56/5/1-3 and 56/B/6. Read each in full from the images, no digit cross-check, never assume a shuffle from a sibling. Measure each page with pdfimages first: outline pages stay sharp at any zoom, picture pages are never rendered above their own ppi.
G5 Expected on every paper: 12 questions, 35 marks, 2 hours; Q1-3 of 2 marks, Q4-11 of 3, Q12 a case of 5. Every BLUEPRINTS row still comes from that paper's own instructions page.
G6 Surface Chemistry (colloids, adsorption, coagulation, electrophoresis, Hardy-Schulze) has left the syllabus: topic T-12-D1, chapter 12, syllabus_status DELETED. Mine it as printed, never drop it, never move it into chapter 03. A question with no matching topic row is never forced into a near one: seed a row with status VERIFY-DEL and add a Q-QUEUE item.
G7 Every reader reports "located n of N" questions and parts against the paper's own count. A blind checker reports MISSING only for the instance_ids in its brief.
G8 No Term 1 paper was supplied. Open no Term 1 line; write in notes/Y2022.md that 2022 holds Term 2 only.

B · YEAR CHECK 2022 (Y§11)
As CLAUDE.md §7 says: blind checker, compare, every mismatch settled on a crop, wrong values fixed by FIX units, CHE-YEARCHECK-2022.md, YC line ticked. The sample takes more rows from each of the ten papers in G4, and rows from both VI papers; the report states rows checked per paper.

C · ADVANCED SORTING
Tools first: port eng_full.py and eng_pairs.py from https://raw.githubusercontent.com/kash24009-bit/ENGLISH-CORE-MINING-INSTRUCTONS-/main/outputs/tools/ to outputs/tools/ as che_full.py and che_pairs.py (read only on the vault, tables through the kit's table()).
C1 SORT 2022 (CHE-10; S6-FOLLOW-2022, then the chapter units, chapter 12 included)
- The sheet cuts stems at 230 characters and options at 120: no row showing "~" is decided without che_full.py.
- Marks never decide a code. A 3-mark Term 2 question and a 2-mark 2026 question with the same solving chain share one code.
- After each chapter: check_s6.py with a blind sample of 10%, at least 8. Two or more disagreements: correct the codebook, re-decide the rows it touches, take a second blind sample with a new seed; keep both results. Then che_pairs.py on the chapter, every listed pair ruled in one line.
C2 FIVE-YEAR AUDIT (2022 to 2026 and the sample paper, chapter by chapter, a fresh reader)
- Identical questions: any question asked more than once must carry the same set of codes. Before 2022, 81 questions repeat word for word and 9 differ. Known case: "Define fuel cell and write its two advantages" is coded CH-02-079 in 2026-56B-Q32A-ii, 077 + 078 in 2025C-56BS-Q32A-ii and 077 + 079 in 2023-5631-Q21A. Some differences are right (a further part in the same question): rule each one.
- Close wording with different codes (che_pairs.py), leaving out parts of one question.
- Every code used once and every look-alike pair from `che_s6.py review`: keep or merge, with the reason.
- The burden is on a change: change only what the CHE-10 §3 test requires. Merges by alias, moves by expand --any, all through ERRATA. Rulings in outputs/logs/s6audit/CH<nn>__RULINGS.csv (kind, codes, rows, ruling, reason).
C3 TWIST MAP (what the board has done, never what it might do)
- For every pattern asked in two or more board years: its different shapes. Columns: code, shape, what is given, what is asked, twist, instance_ids, years, marks.
- twist is one of: straight, reversed (the usual answer is given), data-form (graph, table, structure or words instead), disguised (the idea is not named), combined (joined to another idea), condition-changed, reason-asked, find-the-error, extra-step, other.
- outputs/reports/CHE-TWISTS.csv, and one page per chapter, outputs/instructor/CHE/teacher/CH<nn>-TWISTS.md, at most 25 KB: each pattern's shapes, newest first, each with its paper and question number.
- A second reader labels a blind 10% sample, at least 8 a chapter; every disagreement ruled.

D · MAP AND TEACHER EDITION, 2022 to 2026
1. Fix outputs/tools/che_teacher.py first. It accepts only exam MAIN and COMPT, so it would drop every Term 2 main paper, and it divides by the number of all years. Accept T2, and count years and papers only where the chapter was covered: chapters with no 2022 row count out of 4 years (2023-2026) and out of those years' papers. The rule is in https://raw.githubusercontent.com/kash24009-bit/pyq-physics-minning-instructions-updated/main/outputs/tools/phy_teacher_edition.py.
2. Test it: before 2022, 143 patterns were asked in all four years, 55 of them in chapters 01, 06, 07 and 10. Each of those 55 must still read 4 of 4, or be named with the audit ruling that changed it.
3. Rebuild map and teacher edition with mining_instructor.py and che_teacher.py. No DELETED or VERIFY-DEL pattern in the learning order. Every count matches the instructor's output; print that check.

E · CLOSE
1. S7 and S8 for 2022: derive, workbook, notes/Y2022.md, S8-FILES-2022, year-close 10 of 10.
2. S8 for 2026, 2025 and 2024: a dry run on a copy failed only on file statuses. Give each file its true status through ERRATA (S8-FILES-<year>), never DONE for a file nobody read, then regenerate the workbook and year-close, 10 of 10.
3. With every year closed, rebuild the map without --preview.

F · FINAL PROOF
Extend outputs/tools/che_final_check.py to 2022, one PASS or FAIL line each: every 2022 row coded to a VERIFIED code; format group of every row matches its code; every repeated question carries one set of codes or a written ruling; no unruled pair; every audit chapter has its rulings file; every twist row's instance_ids exist and carry its code; the D2 test; five years closed. Add 2022 and the audit to CHE-S6-VERIFICATION.md. Open one pull request to main, give me its link, don't merge it.

REPORT (CLAUDE.md §11, at most 12 lines): model as shown, papers and schemes mined (n of 20 each), year-check result, blind agreement, what the audit changed, twist map size, the final-check line, years closed, open items, and the path of the file that proves each claim. Every number from the kit or the gate output.
