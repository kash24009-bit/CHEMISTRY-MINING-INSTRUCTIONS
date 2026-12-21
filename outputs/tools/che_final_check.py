#!/usr/bin/env python3
"""che_final_check.py · Chemistry (043) final proof (her plan of 2026-12-12, step G; extended to 2024 by her plan of
2026-12-14, step E: three board years, the 2024 S6 units, a chapter that continues in CH<nn>-2.md; extended to 2023
by her plan of 2026-12-21, step E: four board years, the 2023 S6 units and reviews, 2023 coverage).

Reads only the vault, the instructor's files (outputs/instructor/CHE), the teacher edition (…/teacher) and the
S6 check files (outputs/logs/s6check). Prints PASS or FAIL for each line, then writes
outputs/reports/CHE-S6-VERIFICATION.md (the only file it writes). Every number is computed here.
"""
import collections, csv, hashlib, json, os, re, subprocess, sys

R = "/home/user/chemistry-mining-instructions"
V = os.environ.get("CHE_VAULT", "/home/claude/vault")
E = os.path.join(R, "outputs/instructor/CHE")
T = os.path.join(E, "teacher")
S = os.path.join(R, "outputs/logs/s6check")
UNITS_B04 = ["S6-CH01", "S6-CH02", "S6-CH03", "S6-CH04", "S6-CH05", "S6-CH06", "S6-CH07", "S6-CH08",
             "S6-CH09-1", "S6-CH09-2", "S6-CH10"]
UNITS_2024 = ["S6-CH01-r1010", "S6-CH02-r1017", "S6-CH03-r1023", "S6-CH04-r1029", "S6-CH05-r1033", "S6-CH06-r1038",
              "S6-CH07-r1043", "S6-CH08-r1047", "S6-CH09-r1052", "S6-CH10-r1057"]
UNITS_2023 = ["S6-CH01-r1013", "S6-CH02-r1017-B06", "S6-CH03-r1022", "S6-CH04-r1027", "S6-CH05-r1032", "S6-CH06-r1036",
              "S6-CH07-r1040", "S6-CH08-r1048", "S6-CH09-r1054", "S6-CH10-r1058"]
UNITS = UNITS_B04 + UNITS_2024 + UNITS_2023
EXTRA = [("S6-FIX-CH08", "4"), ("S6-REVIEW-1", "4"), ("S6-REVIEW-2", "4"),
         ("S6-FIX-CH01-2024", "5"), ("S6-FIX-CH02-2024", "5"), ("S6-FIX-CH03-2024", "5"),
         ("S6-REVIEW-3", "5"), ("S6-REVIEW-4", "5"), ("S6-REVIEW-5", "6"), ("S6-REVIEW-6", "6")]
# a review's merges are written by "che_s6.py review" with no unit name; they belong to the review of their chapters
REVIEW_CHAPTERS = {"S6-REVIEW-3": ("01", "02", "03", "04", "05"), "S6-REVIEW-4": ("06", "07", "08", "09", "10"),
                   "S6-REVIEW-5": ("01", "02", "03", "04", "05"), "S6-REVIEW-6": ("06", "07", "08", "09", "10")}
BOARD_YEARS = ("2023", "2024", "2025", "2026")
CHAP_CAP, OV_CAP = 25 * 1024, 10 * 1024
TYPE_CODES = ["RXN", "CNV", "NRX", "MEC", "STR", "DST", "ORD", "CON", "DEF", "NUM", "DRV", "GRF", "DGM", "CMP",
              "MCQ", "AR", "PRD", "EXP", "A-R"]
OK = True


def rows(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def line(passed, text):
    global OK
    OK &= bool(passed)
    print(("PASS " if passed else "FAIL ") + text)


inst = rows(os.path.join(V, "l1/INSTANCES.csv"))
keys = {(r["year"], r["exam"], r["paper_code"], str(int(r["q_no"]))) for r in inst}
tiers = {t["code"]: t for t in rows(os.path.join(E, "INSTRUCTOR-TIERS.csv"))}
chap_files = sorted(f for f in os.listdir(T) if re.fullmatch(r"CH\d\d(-\d+)?\.md", f))
texts = {f: open(os.path.join(T, f), encoding="utf-8").read() for f in chap_files + ["CHEMISTRY-2027-OVERVIEW.md"]}

# 1 every question reference exists in INSTANCES (parsed from the printed files, not from a side list)
REF = re.compile(r"(20\d\d)( compartment)? · (sample paper|[0-9A-Z]+(?:/[0-9A-Z]+)+) · Q(\d+)")
found, bad = 0, []
for f, t in texts.items():
    for m in REF.finditer(t):
        y, comp, pc, q = m.groups()
        exam = "SQP" if pc == "sample paper" else ("COMPT" if comp else "MAIN")
        k = (y, exam, "" if exam == "SQP" else pc, q)
        found += 1
        if k not in keys:
            bad.append(f"{f}: {m.group(0)}")
line(found and not bad, f"1 every question reference exists in INSTANCES ({found} references checked"
     + (f"; missing: {'; '.join(bad[:5])}" if bad else "") + ")")

# 2 counts match the E files: each pattern once, years asked = the tool's n_years, chapter totals = the report's sort
LINE = re.compile(r"^(\d+)\. .*?; (\d+) of " + str(len(BOARD_YEARS)) + r" years, (\d+) of (\d+) papers.*\[(CH-\d\d-\d{3})\]$")
seen, mism, ranks = collections.Counter(), [], {}
for f in chap_files:
    for ln in texts[f].splitlines():
        m = LINE.match(ln)
        if not m:
            continue
        rank, ny, npap, P, code = m.groups()
        seen[code] += 1
        ranks[code] = int(rank)
        t = tiers.get(code)
        if not t or t["n_years"] != ny or t["rank"] != rank or not re.fullmatch(f"CH{t['chapter']}" + r"(-\d+)?\.md", f):
            mism.append(code)
dup = [c for c, n in seen.items() if n != 1]
missing = sorted(set(tiers) - set(seen))
line(not dup and not missing and not mism and len(seen) == len(tiers),
     f"2a every pattern of INSTRUCTOR-TIERS.csv is listed exactly once, with its rank, chapter and years ({len(seen)} of {len(tiers)})"
     + (f"; problems: {', '.join((dup + missing + mism)[:6])}" if dup or missing or mism else ""))
rep = open(os.path.join(E, "INSTRUCTOR-REPORT.md"), encoding="utf-8").read()
def rep_count(label):
    m = re.search(r"^\| " + re.escape(label) + r" \| (\d+) \|$", rep, re.M)
    return int(m.group(1)) if m else None
allrow = re.search(r"^\| All \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", texts["CHEMISTRY-2027-OVERVIEW.md"], re.M)
ov = tuple(int(x) for x in allrow.groups()) if allrow else ()
# B06: with four years the overview's middle column (two or three years) is the report's Most years plus Some years
mid = rep_count("Most years") + (rep_count("Some years") or 0) if len(BOARD_YEARS) > 3 else rep_count("Most years")
want = (len(tiers), rep_count("Every year"), mid, rep_count("Once"), rep_count("Sample paper only"),
        rep_count("Hard"))
line(ov == want, f"2b the overview's totals equal the instructor report's sort (patterns, every year, "
     f"{'most + some years' if len(BOARD_YEARS) > 3 else 'most years'}, once, "
     f"sample paper only, hard: {ov} vs {want})")
pap = {r["paper_id"] for r in inst if r["year"] in BOARD_YEARS and r["exam"] in ("MAIN", "COMPT")}
Ps = {m.group(4) for f in chap_files for ln in texts[f].splitlines() for m in [LINE.match(ln)] if m}
line(Ps == {str(len(pap))}, f"2c every line counts papers out of the {len(pap)} board papers in INSTANCES")

# 3 size caps; no bare chance percentage; no question-type code in the text
sizes = {f: len(t.encode("utf-8")) for f, t in texts.items()}
over = [f"{f} {n}" for f, n in sizes.items() if n >= (OV_CAP if f.startswith("CHEMISTRY") else CHAP_CAP)]
line(not over, f"3a size caps met: every chapter file under {CHAP_CAP} bytes (largest {max(v for k, v in sizes.items() if k.startswith('CH'))}), "
     f"the overview under {OV_CAP} bytes ({sizes['CHEMISTRY-2027-OVERVIEW.md']})" + (f"; over: {', '.join(over)}" if over else ""))
pct = [f for f, t in texts.items() if re.search(r"\d\s*%", t)]
line(not pct, "3b no percentage anywhere in the teacher edition (counts only)" + (f": {pct}" if pct else ""))
codes_in_text = []
for f in chap_files:
    for ln in texts[f].splitlines():
        body = re.sub(r"\[CH-\d\d-\d{3}\]$", "", ln)
        for c in TYPE_CODES:
            if re.search(r"(?<![\w-])" + re.escape(c) + r"(?![\w-])", body):
                codes_in_text.append(f"{f}:{c}")
line(not codes_in_text, "3c question types written in full: no type code in any pattern line" +
     (f" ({', '.join(sorted(set(codes_in_text))[:6])})" if codes_in_text else ""))
order = [c for c, _ in sorted(ranks.items(), key=lambda kv: kv[1])]
line([ranks[c] for c in order] == list(range(1, len(order) + 1)), "3d patterns numbered 1, 2, 3 … in the tool's learning order, no gaps")

# 4 INSTRUCTOR-RUN.json fingerprints unchanged
run = json.load(open(os.path.join(E, "INSTRUCTOR-RUN.json")))
diff = [k for k, h in run["inputs"].items() if sha(os.path.join(V, k)) != h]
diff += [k for k, h in run["outputs"].items() if sha(os.path.join(E, k)) != h]
line(not diff, f"4 INSTRUCTOR-RUN.json fingerprints unchanged ({len(run['inputs'])} inputs, {len(run['outputs'])} outputs)"
     + (f"; changed: {', '.join(diff)}" if diff else ""))
r = subprocess.run([sys.executable, os.path.join(R, "outputs/instructor/mining_instructor.py"), "check"],
                   capture_output=True, text=True, cwd="/home/claude")
line(r.stdout.strip().endswith("CHECK PASS"), "4b mining_instructor.py check: " + r.stdout.strip().splitlines()[-1])

# 5 every S6 unit has its __PROOF.md
nop = [u for u in UNITS if not os.path.exists(os.path.join(S, f"{u}__PROOF.md"))]
line(not nop, f"5 every S6 unit has its __PROOF.md ({len(UNITS) - len(nop)} of {len(UNITS)})" + (f"; missing: {nop}" if nop else ""))

# 6 coverage of 2024: every question row of 2024 has a code, read through CLASSIFY's ERRATA, that resolves to a VERIFIED pattern
reg = {r["code"]: r for r in rows(os.path.join(V, "j/REGISTRY.csv"))}
def canon(c):
    seen = set()
    while c in reg and reg[c]["status"] == "ALIAS" and reg[c].get("alias_of") and c not in seen:
        seen.add(c)
        c = reg[c]["alias_of"]
    return c
code_of = {r["instance_id"]: r["code"] for r in rows(os.path.join(V, "j/CLASSIFY.csv")) if r["code"]}
def eid(e):
    m = re.match(r"ER-B(\d+)-(\d+)", e["errata_id"])
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)
err = rows(os.path.join(V, "l1/ERRATA.csv"))
def of_unit(e, u, b):
    if e["batch"] != b:
        return False
    if re.search(re.escape(u) + r"(?![-\w])", e["reason"] + " " + e["evidence"]):
        return True
    # B06: the chapter is read from the new code, or, for a merge's family row (new = a FAM- id), from the merged code
    m = re.match(r"CH-(\d\d)-", e.get("new", "")) or re.search(r"REGISTRY CH-(\d\d)-\d{3} alias_of", e["evidence"])
    return "che_s6.py review" in e["evidence"] and bool(m) and m.group(1) in REVIEW_CHAPTERS.get(u, ())
extra = [(u, b, sum(1 for e in err if of_unit(e, u, b))) for u, b in EXTRA]
for e in sorted((e for e in err if e["file"].endswith("CLASSIFY.csv") and e["field"] == "code"), key=eid):
    if e["row_id"] in code_of:
        code_of[e["row_id"]] = e["new"]
y24 = [r["instance_id"] for r in inst if r["year"] == "2024"]
coded24 = [i for i in y24 if reg.get(canon(code_of.get(i, "")), {}).get("status") == "VERIFIED"]
p24 = sorted({r["paper_id"] for r in inst if r["year"] == "2024"})
line(len(coded24) == len(y24) and y24, f"6 every 2024 question row is coded to a VERIFIED pattern ({len(coded24)} of {len(y24)} rows, "
     f"{len(p24)} papers)")
y23 = [r["instance_id"] for r in inst if r["year"] == "2023"]
coded23 = [i for i in y23 if reg.get(canon(code_of.get(i, "")), {}).get("status") == "VERIFIED"]
p23 = sorted({r["paper_id"] for r in inst if r["year"] == "2023"})
line(len(coded23) == len(y23) and y23, f"8 every 2023 question row is coded to a VERIFIED pattern ({len(coded23)} of {len(y23)} rows, "
     f"{len(p23)} papers)")

# the verification report
tab = subprocess.run([sys.executable, os.path.join(R, "outputs/tools/check_s6.py"), "table"], capture_output=True, text=True).stdout
allrows = {l.strip("|").split("|")[0].strip(): l for l in tab.splitlines() if l.startswith("| S6-")}
head2 = tab.strip().splitlines()[:2]


def total(units, label):
    t = collections.Counter()
    for u in units:
        c = [x.strip() for x in allrows[u].strip("|").split("|")]
        t["todo"] += int(c[1]); t["dec"] += int(c[2]); t["sample"] += int(c[3])
        a = re.match(r"(\d+) of (\d+)", c[4]); t["agree"] += int(a.group(1)); t["n"] += int(a.group(2))
        t["dis"] += int(c[5]); t["fix"] += int(c[6]); t["pass"] += c[7] == "all PASS"
    pc = 100.0 * t["agree"] / t["n"] if t["n"] else 0
    row = (f"| **{label}: {len(units)} units** | {t['todo']} | {t['dec']} | {t['sample']} | {t['agree']} of {t['n']} = {pc:.1f}% "
           f"| {t['dis']} | {t['fix']} | {t['pass']} of {len(units)} all PASS |")
    return t, pc, row


missing_rows = [u for u in UNITS if u not in allrows]
line(not missing_rows, f"7 check_s6.py table lists every S6 unit ({len(UNITS) - len(missing_rows)} of {len(UNITS)})"
     + (f"; missing: {missing_rows}" if missing_rows else ""))
t04, pc04, row04 = total([u for u in UNITS_B04 if u in allrows], "2025 and 2026 (B04)")
t24, pc24, row24 = total([u for u in UNITS_2024 if u in allrows], "2024 (B05)")
t23, pc23, row23 = total([u for u in UNITS_2023 if u in allrows], "2023 (B06)")
tall, pcall, rowall = total([u for u in UNITS if u in allrows], "All")
out = ["# Chemistry (043) · S6 verification · B04 (2025, 2026), B05 (2024) and B06 (2023)",
       "_Written by outputs/tools/che_final_check.py from check_s6.py and the vault; every number computed._", "",
       "Each unit: che_s6 check and gate check re-run on a scratch copy, coverage (every row decided, every code VERIFIED in "
       "REGISTRY), and a blind sample of 10% of its rows (at least 8, fixed seed) coded again by a reader who did not see the "
       "decisions; each disagreement settled by the CHE-10 §3 test. Proof files: outputs/logs/s6check/<unit>__PROOF.md.", "",
       "## 2025 and 2026 (B04, 2026-12-12)"] + head2 + [allrows[u] for u in UNITS_B04 if u in allrows] + [row04]
out += ["", "## 2024 (B05, 2026-12-14)"] + head2 + [allrows[u] for u in UNITS_2024 if u in allrows] + [row24]
out += ["", f"2024 coverage: INSTANCES holds {len(y24)} question rows for 2024 in {len(p24)} papers; {len(coded24)} of them are coded "
        "to a VERIFIED pattern (CLASSIFY read through its ERRATA). A 2024 row total typed by hand in an earlier thread message "
        "was wrong; this computed count is the right one."]
out += ["", "## 2023 (B06, 2026-12-21)"] + head2 + [allrows[u] for u in UNITS_2023 if u in allrows] + [row23]
out += ["", f"2023 coverage: INSTANCES holds {len(y23)} question rows for 2023 in {len(p23)} papers; {len(coded23)} of them are coded "
        "to a VERIFIED pattern (CLASSIFY read through its ERRATA). Unit S6-CH02-r1017-B06 is 2023's chapter 02 unit, renamed so "
        "its files do not overwrite 2024's S6-CH02-r1017 (CHE-03 addendum B6-8).",
        "", "## All units", head2[0], head2[1], rowall]
out += ["", "## Units that changed decisions after the chapters (through ERRATA, gate checks PASS)",
        "| Unit | Batch | ERRATA rows |", "|---|---|---|"] + [f"| {u} | {b} | {n} |" for u, b, n in extra]
out += ["", f"Final check: {'every line PASS' if OK else 'FAIL, see the check output'}."]
os.makedirs(os.path.join(R, "outputs/reports"), exist_ok=True)
open(os.path.join(R, "outputs/reports/CHE-S6-VERIFICATION.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"TOTALS 2024 units {len(UNITS_2024)} · decided {t24['dec']} · sample {t24['sample']} · agreement {t24['agree']} of {t24['n']} = "
      f"{pc24:.1f}% · disagreements {t24['dis']} · fixes {t24['fix']}")
print(f"TOTALS 2023 units {len(UNITS_2023)} · decided {t23['dec']} · sample {t23['sample']} · agreement {t23['agree']} of {t23['n']} = "
      f"{pc23:.1f}% · disagreements {t23['dis']} · fixes {t23['fix']}")
print(f"TOTALS all units {len(UNITS)} · rows on TODO {tall['todo']} · decided {tall['dec']} · sample {tall['sample']} · "
      f"agreement {tall['agree']} of {tall['n']} = {pcall:.1f}% · disagreements {tall['dis']} · fixes {tall['fix']} · "
      + " · ".join(f"{u} {n} errata" for u, b, n in extra))
print(f"COVERAGE 2024 rows {len(y24)} · coded {len(coded24)} · papers {len(p24)}")
print(f"COVERAGE 2023 rows {len(y23)} · coded {len(coded23)} · papers {len(p23)}")
print("FINAL " + ("PASS" if OK else "FAIL"))
sys.exit(0 if OK else 1)
