# PYQ Pattern Mining · Chemistry (043)

Every CBSE Class 12 Chemistry board paper and marking scheme she supplies, mined into a verified question ledger. Since 4 Dec 2026 (her decision) this repository mines papers, sample papers and marking schemes only; patterns wait for the pattern phase, and packs, mocks and predictions are the Mining Instructor's, in the `MINING-INSTRUCTOR` repository. Ported on 2026-11-20 from her Physics (042) project, with every rule it learned; it runs on her mining account so her lessons keep their own.

## Files
| File | What it is |
|---|---|
| `CLAUDE.md` | Read first by every session: authority, truth rules, boot, the per-paper loop, her decisions |
| `CHE-00-CUSTOM-INSTRUCTIONS.md` | The project's law (CI§) |
| `CHE-02-PROTOCOL.md` | Schemas, reading and notation rules, blueprint classes, registers (P§) |
| `CHE-03-MISTAKES-LEDGER.md` | Every lesson from the Physics project, carried as history |
| `CHE-04-CBSE-INTELLIGENCE.md` | What CBSE has published for Chemistry, each fact labelled VERIFIED, REPORTED or RECALLED |
| `CHE-05-SYLLABUS-2026-27.csv` | The 2026-27 syllabus, topic by topic (verified again at Batch 0) |
| `CHE-06-ARCHETYPE-SEED.csv` | DRAFT patterns to start from; none counts until a real question verifies it |
| `CHE-07-CLAUDE-CODE-RUNBOOK.md` | Procedures and commands (R§) |
| `CHE-08-YEAR-PLAYBOOK.md` | How a year is mined (Y§) |
| `CHE-09-WORK-PLAN.md` | The order of work and its arithmetic |
| `CHE-10-PATTERN-SORTING.md` | How every row gets its pattern (S6): only in a `Patterns <year>.` session, when the Mining Instructor plans it |
| `RULE-CARD.md` | The readers' rules, with section B-CHE for reading Chemistry |
| `.claude/agents/che-reader.md` | The reader subagent |
| `pyqkit.py`, `che_code_env.py`, `che_gate.py`, `che_marks.py`, `che_s6.py` | The kit and tools, tested |
| `outputs/tools/` | Claude Code's own helpers, as Physics ran them: page bands, crop sheets, the paper, sibling and scheme worksheets, the usage measure, the notes filer |
| `PORT-PROGRESS.md` | What the port did, step by step |

## Moved out on 4 Dec 2026 (her decision)
`MINING-INSTRUCTOR.md`, `mining_instructor.py` and `CHE-11-TEACHING-HANDOFF.md` now live in the `MINING-INSTRUCTOR` repository (with the Mining Instructor's prompt and its tools). Nothing of them was lost.

## How it starts
1. She adds, once, to this repository: the official 2026-27 syllabus PDF and the 2026-27 sample paper with its marking scheme; and the year's papers and schemes in their own repositories, as for Physics.
2. In a session on this repository she types `Batch 0.`; then `Go.` each session after that.
3. Patterns (only when the Mining Instructor plans them): `Patterns <year>.` in a session on this repository. Packs, mocks, tests and predictions: a session on the `MINING-INSTRUCTOR` repository.
