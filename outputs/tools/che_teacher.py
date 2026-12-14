#!/usr/bin/env python3
"""che_teacher.py · Chemistry (043) Teacher Edition of the 2027 map (her plan of 2026-12-12, step F).

Reads only: the vault (j/, l1/) and the instructor's files in outputs/instructor/CHE/ (step E).
Writes only: outputs/instructor/CHE/teacher/ (one file per chapter, CHEMISTRY-2027-OVERVIEW.md,
TEACHER-REFS.csv listing every question reference it printed, for the final check).
Every number it prints is computed here from those files; nothing is typed.
"""
import collections, csv, hashlib, json, os, re, sys

V = os.environ.get("CHE_VAULT", "/home/claude/vault")
E = os.environ.get("CHE_INSTR", "/home/user/chemistry-mining-instructions/outputs/instructor/CHE")
OUT = os.path.join(E, "teacher")
BOARD_YEARS = ("2025", "2026")

TYPES = {"RXN": "reaction or product", "CNV": "conversion in steps", "NRX": "named reaction", "MEC": "mechanism",
         "STR": "structure or name", "DST": "distinguishing test", "ORD": "arrange in order",
         "CON": "explain", "DEF": "definition or law", "NUM": "numerical", "DRV": "derivation",
         "GRF": "graph", "DGM": "diagram", "CMP": "compare", "MCQ": "multiple choice",
         "AR": "assertion and reason", "PRD": "predict", "EXP": "experiment-based"}
PLAIN = [(r"\(MCQ\)", "(multiple choice)"), (r"\(A-R\)", "(assertion and reason)")]


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def plain(s):
    for a, b in PLAIN:
        s = re.sub(a, b, s)
    return s.strip()


def g(x):
    try:
        v = float(x)
        return f"{v:g}"
    except (TypeError, ValueError):
        return ""


def qref(r):
    """'2026 · 56/1/1 · Q19' ; compartment and sample paper named in words."""
    if r["exam"] == "SQP":
        return f"{r['year']} · sample paper · Q{int(r['q_no'])}"
    exam = " compartment" if r["exam"] == "COMPT" else ""
    return f"{r['year']}{exam} · {r['paper_code']} · Q{int(r['q_no'])}"


def order_key(r):
    return (-int(r["year"]), {"MAIN": 0, "COMPT": 1, "SQP": 2}.get(r["exam"], 3), r["paper_code"], int(r["q_no"]))


def main():
    run_before = sha(os.path.join(E, "INSTRUCTOR-RUN.json"))
    tiers = rows(os.path.join(E, "INSTRUCTOR-TIERS.csv"))
    tiers.sort(key=lambda t: int(t["rank"]))
    inst = {r["instance_id"]: r for r in rows(os.path.join(V, "l1/INSTANCES.csv"))}
    cls = [r for r in rows(os.path.join(V, "j/CLASSIFY.csv")) if r["code"]]
    syl = {}
    for s in rows(os.path.join(V, "j/SYLLABUS.csv")):
        syl.setdefault(s["chapter"], s["chapter_name"])
    by = collections.defaultdict(list)
    for c in cls:
        r = inst.get(c["instance_id"])
        if r:
            by[c["code"]].append(r)
    board_papers = sorted({r["paper_id"] for r in inst.values() if r["year"] in BOARD_YEARS and r["exam"] in ("MAIN", "COMPT")})
    P = len(board_papers)
    os.makedirs(OUT, exist_ok=True)
    refs, chap_lines, chap_stats = [], collections.defaultdict(list), collections.defaultdict(collections.Counter)
    for t in tiers:
        code, ch = t["code"], t["chapter"]
        rs = by.get(code, [])
        board = [r for r in rs if r["year"] in BOARD_YEARS and r["exam"] in ("MAIN", "COMPT")]
        sqp = [r for r in rs if r["exam"] == "SQP"]
        years = sorted({r["year"] for r in board})
        papers = sorted({r["paper_id"] for r in board})
        marks = sorted({float(r["marks_part"]) for r in board + sqp if g(r["marks_part"])}) or \
            sorted({float(r["q_marks_printed"]) for r in board + sqp if g(r["q_marks_printed"]) and not r["part"]})
        # proof: up to 3 questions from different papers, board first, newest first in print
        seen, pick = set(), []
        for r in sorted(board, key=order_key) + sorted(sqp, key=order_key):
            k = (r["year"], r["exam"], r["paper_code"], r["q_no"])
            if r["paper_id"] in {p["paper_id"] for p in pick} or k in seen:
                continue
            seen.add(k)
            pick.append(r)
            if len(pick) == 3:
                break
        pick.sort(key=order_key)
        proof = "; ".join(qref(r) for r in pick)
        for r in pick:
            refs.append({"code": code, "ref": qref(r), "year": r["year"], "exam": r["exam"],
                         "paper_code": r["paper_code"], "q_no": str(int(r["q_no"])), "instance_id": r["instance_id"]})
        asked = f"{len(years)} of {len(BOARD_YEARS)} years, {len(papers)} of {P} papers"
        if sqp:
            asked += ", sample paper"
        mk = ", ".join(g(m) for m in marks)
        if mk:
            mtxt = f"{mk} mark{'s' if mk != '1' else ''}"
        elif {g(r["q_marks_printed"]) for r in board + sqp} - {""}:
            qm = sorted({float(r["q_marks_printed"]) for r in board + sqp if g(r["q_marks_printed"])})
            mtxt = f"in a {' or '.join(g(m) for m in qm)}-mark question"
        else:
            mtxt = "marks not printed per part"
        typ = TYPES.get(t["q_type"], t["q_type"])
        sort = "" if t["keep_return"] != "Return" else f" Returned for now: {t['reason']}."
        ask = re.sub(r"^Asks you to ", "", plain(t["asks_you_to"]))
        line = (f"{t['rank']}. {plain(t['name'])}: {ask} {typ}; {asked}; {mtxt}; "
                f"{t['difficulty'].lower()}.{sort} PROOF: {proof or 'none on a paper'}. [{code}]")
        chap_lines[ch].append(line)
        st = chap_stats[ch]
        st["patterns"] += 1
        st["both"] += len(years) == len(BOARD_YEARS)
        st["one"] += len(years) == 1
        st["sqp_only"] += (not years) and bool(sqp)
        st["first"] = st["first"] or int(t["rank"])
        st["hard"] += t["difficulty"] == "Hard"
    sizes = {}
    for ch in sorted(chap_lines):
        name = syl.get(ch, "")
        st = chap_stats[ch]
        head = [f"# Chemistry 2027 · Chapter {ch} {name} · Teacher edition · PREVIEW",
                "",
                f"{st['patterns']} patterns, each once, in the learning order: {st['both']} asked in both board years, "
                f"{st['one']} in one, {st['sqp_only']} only in the 2027 sample paper. How to read a line: the overview.",
                ""]
        text = "\n".join(head + chap_lines[ch]) + "\n"
        p = os.path.join(OUT, f"CH{ch}.md")
        open(p, "w", encoding="utf-8").write(text)
        sizes[f"CH{ch}.md"] = len(text.encode("utf-8"))
    # overview
    cases = rows(os.path.join(V, "l1/CASES.csv"))
    pid = {}
    for r in inst.values():
        pid.setdefault(r["paper_id"], r)
    cgroup = collections.defaultdict(lambda: collections.defaultdict(list))
    for c in cases:
        m = re.match(r'Case (?:"([^"]+)"|on ([^:]+)):', c["context"])
        title = (m.group(1) or m.group(2)).strip() if m else c["context"][:40]
        r0 = pid[c["paper_id"]]
        r = dict(r0, q_no=c["q_no"])
        cgroup[c["chapter"]][(r["year"], title, c["context"])].append(r)
        refs.append({"code": c["case_id"], "ref": qref(r), "year": r["year"], "exam": r["exam"],
                     "paper_code": r["paper_code"], "q_no": str(int(c["q_no"])), "instance_id": ""})
    tot = collections.Counter()
    for st in chap_stats.values():
        tot.update({k: v for k, v in st.items() if k != "first"})
    cal = open(os.path.join(E, "INSTRUCTOR-CALIBRATION.md"), encoding="utf-8").read().splitlines()
    wline = next((x for x in cal if x.startswith("Weights chosen")), "")
    calib = re.search(r"\(([^()]*\([^()]*\)[^()]*|[^()]*)\)", wline)
    calib = calib.group(1) if calib else "uncalibrated"
    O = ["# Chemistry (043) · 2027 map · Teacher edition · overview · PREVIEW", "",
         "## How far to trust it (read this once)",
         f"Only two board years are mined ({' and '.join(BOARD_YEARS)}), so the instructor's chances are {calib}. "
         "No chance percentage is shown anywhere: each pattern shows counts instead (years asked, board papers asked in). "
         "With two years the spread across a year's sets is the strongest signal. Because no chance exists yet, the "
         "instructor's learning order falls back to chapter order; it is not a ranking. No year is closed, so every file is "
         "stamped PREVIEW.", "",
         "## A · How to read a pattern line",
         f"Each line: the number in the learning order; the pattern in plain words, then what it asks you to do; its "
         f"question type; in how many of the {len(BOARD_YEARS)} board years and of the {P} board papers (main and compartment) "
         "it was asked, and 'sample paper' when the 2027 sample paper has it; the marks it came as (or 'in a 5-mark question' when no "
         "part mark is printed); its difficulty; then PROOF: up to three real questions from different papers, newest first, "
         "as year · paper · question. Its code comes last, in brackets, for the instructor only.", "",
         "## B · The chapters",
         "| Chapter | Patterns | Both years | One year | Sample paper only | Hard | Starts at |",
         "|---|---|---|---|---|---|---|"]
    for ch in sorted(chap_stats):
        st = chap_stats[ch]
        O.append(f"| {ch} {syl.get(ch, '')} | {st['patterns']} | {st['both']} | {st['one']} | {st['sqp_only']} | {st['hard']} | {st['first']} |")
    O.append(f"| All | {tot['patterns']} | {tot['both']} | {tot['one']} | {tot['sqp_only']} | {tot['hard']} | |")
    bps = rows(os.path.join(V, "l1/BLUEPRINTS.csv"))
    sq = next((b for b in bps if b.get("exam") == "SQP" and b.get("year") == "2027"), None)
    O += ["", "## C · The 2027 paper"]
    if sq:
        O.append(f"From the 2026-27 sample paper: {sq.get('n_questions')} questions, {g(sq.get('total_marks'))} marks, "
                 f"sections {sq.get('sections')}. The same blueprint was used in {' and '.join(BOARD_YEARS)}; "
                 "the full map is INSTRUCTOR-2027-MAP.md.")
    O += ["", "## D · Case-based passages, by chapter and year",
          "Each line: the passage, then every paper that printed it (year · paper · question)."]
    for ch in sorted(cgroup):
        O.append(f"- **{ch} {syl.get(ch, '')}**")
        for (yr, title, _ctx), rs in sorted(cgroup[ch].items(), key=lambda kv: (-int(kv[0][0]), kv[0][1], kv[0][2])):
            rs.sort(key=order_key)
            O.append(f"  - {title[0].upper() + title[1:]}: " + "; ".join(qref(r) for r in rs))
    ov = "\n".join(O) + "\n"
    open(os.path.join(OUT, "CHEMISTRY-2027-OVERVIEW.md"), "w", encoding="utf-8").write(ov)
    sizes["CHEMISTRY-2027-OVERVIEW.md"] = len(ov.encode("utf-8"))
    with open(os.path.join(OUT, "TEACHER-REFS.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["code", "ref", "year", "exam", "paper_code", "q_no", "instance_id"])
        w.writeheader()
        w.writerows(refs)
    print(f"teacher: {len(chap_lines)} chapter files, {tot['patterns']} patterns, {len(refs)} question references, P={P}")
    for k, v in sorted(sizes.items()):
        print(f"  {k} {v} bytes")
    print("INSTRUCTOR-RUN.json unchanged:", sha(os.path.join(E, "INSTRUCTOR-RUN.json")) == run_before)


if __name__ == "__main__":
    main()
