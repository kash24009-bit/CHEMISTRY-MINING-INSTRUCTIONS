#!/usr/bin/env python3
"""che_final_check.py · Chemistry (043) final proof (her plan of 2026-12-12, step G).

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
UNITS = ["S6-CH01", "S6-CH02", "S6-CH03", "S6-CH04", "S6-CH05", "S6-CH06", "S6-CH07", "S6-CH08",
         "S6-CH09-1", "S6-CH09-2", "S6-CH10"]
EXTRA = ["S6-FIX-CH08", "S6-REVIEW-1", "S6-REVIEW-2"]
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
chap_files = sorted(f for f in os.listdir(T) if re.fullmatch(r"CH\d\d\.md", f))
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
LINE = re.compile(r"^(\d+)\. .*?; (\d+) of 2 years, (\d+) of (\d+) papers.*\[(CH-\d\d-\d{3})\]$")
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
        if not t or t["n_years"] != ny or t["rank"] != rank or f != f"CH{t['chapter']}.md":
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
allrow = re.search(r"^\| All \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", texts["CHEMISTRY-2027-OVERVIEW.md"], re.M)
ov = tuple(int(x) for x in allrow.groups()) if allrow else ()
want = (len(tiers), rep_count("Every year"), rep_count("Once"), rep_count("Sample paper only"), rep_count("Hard"))
line(ov == want, f"2b the overview's totals equal the instructor report's sort (patterns, every year, once, sample paper only, hard: {ov} vs {want})")
pap = {r["paper_id"] for r in inst if r["year"] in ("2025", "2026") and r["exam"] in ("MAIN", "COMPT")}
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

# the verification report
tab = subprocess.run([sys.executable, os.path.join(R, "outputs/tools/check_s6.py"), "table"], capture_output=True, text=True).stdout
trows = [l for l in tab.splitlines() if l.startswith("| S6-")]
tot = collections.Counter()
for l in trows:
    c = [x.strip() for x in l.strip("|").split("|")]
    tot["todo"] += int(c[1]); tot["dec"] += int(c[2]); tot["sample"] += int(c[3])
    a = re.match(r"(\d+) of (\d+)", c[4]); tot["agree"] += int(a.group(1)); tot["n"] += int(a.group(2))
    tot["dis"] += int(c[5]); tot["fix"] += int(c[6]); tot["pass"] += c[7] == "all PASS"
err = rows(os.path.join(V, "l1/ERRATA.csv"))
extra = [(u, sum(1 for e in err if e["batch"] == "4" and re.search(re.escape(u) + r"(?![-\w])", e["reason"] + " " + e["evidence"])))
         for u in EXTRA]
out = ["# Chemistry (043) · S6 verification · B04 · 2026-12-12",
       "_Written by outputs/tools/che_final_check.py from check_s6.py and the vault; every number computed._", "",
       "Each unit: che_s6 check and gate check re-run on a scratch copy, coverage (every row decided, every code VERIFIED in "
       "REGISTRY), and a blind sample of 10% of its rows (at least 8, fixed seed) coded again by a reader who did not see the "
       "decisions; each disagreement settled by the CHE-10 §3 test. Proof files: outputs/logs/s6check/<unit>__PROOF.md.", "",
       tab.split("\n| S6-")[0].strip().splitlines()[0], tab.split("\n| S6-")[0].strip().splitlines()[1]] + trows
pct_all = 100.0 * tot["agree"] / tot["n"] if tot["n"] else 0
out.append(f"| **All {len(trows)} units** | {tot['todo']} | {tot['dec']} | {tot['sample']} | {tot['agree']} of {tot['n']} = {pct_all:.1f}% "
           f"| {tot['dis']} | {tot['fix']} | {tot['pass']} of {len(trows)} all PASS |")
out += ["", "## Units that changed decisions after the chapters (through ERRATA, gate checks PASS)",
        "| Unit | ERRATA rows (batch 4) |", "|---|---|"] + [f"| {u} | {n} |" for u, n in extra]
out += ["", f"Final check: {'every line PASS' if OK else 'FAIL, see the check output'}."]
os.makedirs(os.path.join(R, "outputs/reports"), exist_ok=True)
open(os.path.join(R, "outputs/reports/CHE-S6-VERIFICATION.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"TOTALS units {len(trows)} · rows on TODO {tot['todo']} · decided {tot['dec']} · sample {tot['sample']} · "
      f"agreement {tot['agree']} of {tot['n']} = {pct_all:.1f}% · disagreements {tot['dis']} · fixes {tot['fix']} · "
      + " · ".join(f"{u} {n} errata" for u, n in extra))
print("FINAL " + ("PASS" if OK else "FAIL"))
sys.exit(0 if OK else 1)
