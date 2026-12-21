#!/usr/bin/env python3
"""che_teacher.py · Chemistry (043) Teacher Edition of the 2027 map (her plan of 2026-12-12, step F;
three board years from her plan of 2026-12-14, step D: 2024, 2025, 2026; four from her plan of 2026-12-21,
step D: 2023 added. B06 edits: the "some years" count is named two or three years; the blueprint sentence is
computed from BLUEPRINTS, because 2023 used another blueprint).

Reads only: the vault (j/, l1/) and the instructor's files in outputs/instructor/CHE/ (step E).
Writes only: outputs/instructor/CHE/teacher/ (one file per chapter, CHEMISTRY-2027-OVERVIEW.md,
TEACHER-REFS.csv listing every question reference it printed, for the final check).
Every number it prints is computed here from those files; nothing is typed.
"""
import collections, csv, hashlib, json, os, re, sys

V = os.environ.get("CHE_VAULT", "/home/claude/vault")
E = os.environ.get("CHE_INSTR", "/home/user/chemistry-mining-instructions/outputs/instructor/CHE")
OUT = os.path.join(E, "teacher")
BOARD_YEARS = ("2023", "2024", "2025", "2026")
CHAP_CAP = 25 * 1024   # the chapter files' size cap in bytes, as in che_final_check.py
NW = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}
SOME_WORDS = " or ".join(NW[k] for k in range(2, len(BOARD_YEARS)))   # years strictly between one and all

TYPES = {"RXN": "reaction or product", "CNV": "conversion in steps", "NRX": "named reaction", "MEC": "mechanism",
         "STR": "structure or name", "DST": "distinguishing test", "ORD": "arrange in order",
         "CON": "explain", "DEF": "definition or law", "NUM": "numerical", "DRV": "derivation",
         "GRF": "graph", "DGM": "diagram", "CMP": "compare", "MCQ": "multiple choice",
         "AR": "assertion and reason", "PRD": "predict", "EXP": "experiment-based"}
PLAIN = [(r"\(MCQ\)", "(multiple choice)"), (r"\(A-R\)", "(assertion and reason)")]


def bp_sentence(bps, sq):
    """Which board years used the sample paper's blueprint (main papers), computed from BLUEPRINTS."""
    same, other = [], {}
    for y in BOARD_YEARS:
        b = [x for x in bps if x.get("year") == y and x.get("exam") == "MAIN"]
        keys = {(x.get("n_questions"), x.get("total_marks"), x.get("sections")) for x in b}
        if keys == {(sq.get("n_questions"), sq.get("total_marks"), sq.get("sections"))}:
            same.append(y)
        else:
            other[y] = keys
    t = "The same blueprint was used in " + (", ".join(same[:-1]) + " and " + same[-1] if len(same) > 1 else same[0]) if same else "No board year used this blueprint"
    for y, keys in other.items():
        t += "; " + y + " used another: " + "; ".join(f"{q} questions, {m} marks, sections {sec}" for q, m, sec in sorted(keys))
    return t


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
    # CLASSIFY read through its code ERRATA in id order, as the kit does (2026-12-14: the 2024 S6 reviews merged
    # codes by ERRATA, and the raw file still carries the old codes)
    code_of = {r["instance_id"]: r["code"] for r in rows(os.path.join(V, "j/CLASSIFY.csv")) if r["code"]}
    def eid(r):
        m = re.match(r"ER-B(\d+)-(\d+)", r["errata_id"])
        return (int(m.group(1)), int(m.group(2))) if m else (0, 0)
    for e in sorted((e for e in rows(os.path.join(V, "l1/ERRATA.csv"))
                     if e["file"].endswith("CLASSIFY.csv") and e["field"] == "code"), key=eid):
        if e["row_id"] in code_of:
            code_of[e["row_id"]] = e["new"]
    cls = [{"instance_id": i, "code": c} for i, c in code_of.items() if c]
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
        st["all"] += len(years) == len(BOARD_YEARS)
        st["some"] += 1 < len(years) < len(BOARD_YEARS)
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
                f"{st['patterns']} patterns, each once, in the learning order: {st['all']} asked in all {NW[len(BOARD_YEARS)]} board years, "
                f"{st['some']} in {SOME_WORDS}, {st['one']} in one, {st['sqp_only']} only in the 2027 sample paper. "
                "How to read a line: the overview.",
                ""]
        # 2026-12-14: three years give more patterns than one 25 KB file holds; a chapter over the cap continues in
        # CH<nn>-2.md (then -3), split between lines in the learning order, so no line is shortened or dropped
        parts, cur = [], []
        for ln in chap_lines[ch]:
            trial = "\n".join(head + ["(part 9 of 9; continued from CH00-9.md; continues in CH00-9.md)", ""] + cur + [ln]) + "\n"
            if cur and len(trial.encode("utf-8")) >= CHAP_CAP:
                parts.append(cur)
                cur = []
            cur.append(ln)
        parts.append(cur)
        for k, part in enumerate(parts, 1):
            fn = f"CH{ch}.md" if k == 1 else f"CH{ch}-{k}.md"
            note = []
            if len(parts) > 1:
                prevf = f"CH{ch}.md" if k == 2 else f"CH{ch}-{k - 1}.md"
                prev = "" if k == 1 else f"; continued from {prevf}"
                nxt = f"; continues in CH{ch}-{k + 1}.md" if k < len(parts) else ""
                note = [f"(part {k} of {len(parts)}{prev}{nxt})", ""]
            text = "\n".join(head + note + part) + "\n"
            open(os.path.join(OUT, fn), "w", encoding="utf-8").write(text)
            sizes[fn] = len(text.encode("utf-8"))
        for old in os.listdir(OUT):
            m = re.fullmatch(r"CH" + ch + r"-(\d+)\.md", old)
            if m and int(m.group(1)) > len(parts):
                os.remove(os.path.join(OUT, old))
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
    tl = [x for x in cal if x.startswith("Patterns - trust") or x.startswith("Families - trust")]
    trust = " ".join(x.replace(" - trust:", ", trust:").replace(" - trust NOT claimed:", ", trust NOT claimed:") for x in tl)
    O = ["# Chemistry (043) · 2027 map · Teacher edition · overview · PREVIEW", "",
         "## How far to trust it (read this once)",
         f"{NW[len(BOARD_YEARS)].capitalize()} board years are mined ({', '.join(BOARD_YEARS[:-1])} and {BOARD_YEARS[-1]}), "
         f"so the instructor could test his ranking on the later years: the chances are {calib}. {trust} "
         "No chance percentage is shown anywhere in this edition: each pattern shows counts instead (years asked, board "
         "papers asked in), which a teacher can check on the papers. The learning order is the instructor's ranking across "
         "the whole subject, so each chapter's numbers are not consecutive; the overview says where each chapter starts. "
         "A chapter longer than one file continues in a second file (CH02.md, then CH02-2.md). "
         "No year is closed, so every file is stamped PREVIEW.", "",
         "## A · How to read a pattern line",
         f"Each line: the number in the learning order; the pattern in plain words, then what it asks you to do; its "
         f"question type; in how many of the {len(BOARD_YEARS)} board years and of the {P} board papers (main and compartment) "
         "it was asked, and 'sample paper' when the 2027 sample paper has it; the marks it came as (or 'in a 5-mark question' when no "
         "part mark is printed); its difficulty; then PROOF: up to three real questions from different papers, newest first, "
         "as year · paper · question. Its code comes last, in brackets, for the instructor only.", "",
         "## B · The chapters",
         f"| Chapter | Patterns | All {NW[len(BOARD_YEARS)]} years | {SOME_WORDS.capitalize()} years | One year | Sample paper only | Hard | Starts at |",
         "|---|---|---|---|---|---|---|---|"]
    for ch in sorted(chap_stats):
        st = chap_stats[ch]
        O.append(f"| {ch} {syl.get(ch, '')} | {st['patterns']} | {st['all']} | {st['some']} | {st['one']} | {st['sqp_only']} | {st['hard']} | {st['first']} |")
    O.append(f"| All | {tot['patterns']} | {tot['all']} | {tot['some']} | {tot['one']} | {tot['sqp_only']} | {tot['hard']} | |")
    bps = rows(os.path.join(V, "l1/BLUEPRINTS.csv"))
    sq = next((b for b in bps if b.get("exam") == "SQP" and b.get("year") == "2027"), None)
    O += ["", "## C · The 2027 paper"]
    if sq:
        O.append(f"From the 2026-27 sample paper: {sq.get('n_questions')} questions, {g(sq.get('total_marks'))} marks, "
                 f"sections {sq.get('sections')}. {bp_sentence(bps, sq)}; "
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
