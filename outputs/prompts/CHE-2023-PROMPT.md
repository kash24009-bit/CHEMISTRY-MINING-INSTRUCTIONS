CHEMISTRY 2023 · mine, year check, patterns, map · her decisions 2026-12-21

Read CLAUDE.md in full first. It wins over everything here except the decisions this prompt makes.
Work only in this channel: never start a Claude Code session, a scheduled task, a check-in or a wake-up (those bill my plan, not the Duet credit). Never two channels on one vault. "Stop." = finish the gate step, commit, push, report. "cut it off" = save what is done and stop at once.

MY DECISIONS (record them where the kit records her decisions)
- Chemistry 2023 and Maths 2023 run side by side in separate channels, one vault each. This replaces the Chemistry → Maths alternation, for 2023 only.
- "Patterns 2023." is my word for this channel: after the year check, go straight on to C, D and E.

0 · START
1. Run the setup (CLAUDE.md §6). The vault it restores must have the year checks of B0, 2026, 2025 and 2024 ticked and no open line that is not DEFERRED. If not, stop and tell me in one line which vault it restored and what is open.
2. Save this prompt word for word as outputs/prompts/CHE-2023-PROMPT.md and commit it. A resumed session reads it first.
3. Two-line boot report, then work.

A · MINE 2023 (Y§2 intake, then the per-paper loop of CLAUDE.md §7)
Sources. CHEM-PHYSICS-2023-PYQS: CHEMISTRY (25).zip = 15 main papers 56/1/1–56/5/3 + the main VI paper; Chemistry (24).zip = compartment 56/C/1–3 + the compartment VI paper + 3 Economics papers. CHEM-2023-MS: Chemistry (27).zip = 16 main schemes; Chemistry (26).zip = 4 compartment schemes. In scope: 20 papers, 20 schemes. These were checked before you start (sha256, pages, text layers); confirm each one on its page-1 image anyway.
G1 Identity from the page image, never the file name: series HFG1E/1–HFG1E/5 and HFG1E/C, SET, Q.P. code; sha256 into FILES. Report "identified n of 40" from the kit's count.
G2 "58_C_1/58_C_2/58_C_3 Economics.pdf" are another subject: registered out of scope as the kit registers foreign files, never mined.
G3 Both VI papers print "Q.P. Code 56(B)" and "Set-5", and they are DIFFERENT papers (different sha256, different text).
   Main VI = "56 B Chemistry for Visually Impaired.pdf" (CHEMISTRY (25).zip, with the main sets); its scheme = "043_56_(B)Chemistry (Main paper)new.pdf" (header: Senior Secondary School Examination, 2023).
   Compartment VI = "56_C_B Chemistry.pdf" (Chemistry (24).zip, with 56/C/1–3); its scheme = "043_MS_56_(B).pdf" (header: Supplementary Examination, July-2023, PAPER CODE 56 (B)).
   Ids: the kit's Y§2 rule, one main and one compartment, as the 2024 and 2025 VI papers have. Before S5 applies either VI scheme, a reader proves on the images that it fits its paper on three questions (the first MCQ, one 3-mark, one 5-mark) and writes that proof into the S5 part file. If it does not fit, the schemes are swapped: ERRATA with page evidence, then the right scheme. A printed code alone never decides a VI paper.
G4 "new", "Final" and "(1)" in scheme names are not duplicates: one file per code, no two files share a sha256.
G5 The 2023 text layers say 35 questions, 70 marks, five sections (2024 printed 33). Every BLUEPRINTS row comes from that paper's own instructions-page image.
G6 2023 used the 2022-23 syllabus. A question on a topic the kit marks DELETED or VERIFY-DEL is mined as printed and tagged as the kit tags it, never dropped.
G7 Every reader reports "located n of N" questions and parts against the paper's own count. An MCQ whose scheme letter and printed option words disagree: record both, add a Q-QUEUE item. A blind checker reports MISSING only for the instance_ids in its brief.

B · YEAR CHECK 2023 (Y§11)
As CLAUDE.md §7 says: blind checker, compare, every mismatch settled on a crop, wrong values fixed by FIX units, CHE-YEARCHECK-2023.md, YC line ticked. The blind sample includes rows from both VI papers and from the compartment series; the report states rows checked per paper.

C · PATTERNS 2023 (CHE-10; the year's DEFERRED lines in order)
S6 as the 2024 run did: S6-FOLLOW-2023, then the chapter units, each verified by a blind re-sort of a sample ("blind k of m" in its checkpoint), every disagreement ruled on the page image and fixed by an S6-FIX unit. New archetype codes only in REGISTRY.csv. Then any no-scheme lines (none expected), S7 with the year workbook, S8. Each line ticked through the gate.

D · MAP AND TEACHER EDITION for 2023–2026
Rebuild them with the same tools and commands the 2024 run used (outputs/instructor/mining_instructor.py, outputs/tools/che_teacher.py) so 2023 is in every count. Every count in the map and the teacher edition matches the instructor's own output; print that check.

E · FINAL PROOF
Extend outputs/tools/che_final_check.py to 2023 and run it: every line PASS. Add the 2023 units to outputs/reports/CHE-S6-VERIFICATION.md. Open one pull request from your branch to main, give me its link, don't merge it.

REPORT (CLAUDE.md §11, at most 12 lines): papers and schemes mined (n of 20 each), year-check result, S6 blind results, the final-check summary line, open items, and the path of the file that proves each claim. Every number from the kit or the gate output.
