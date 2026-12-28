#!/usr/bin/env python3
"""check_s6.py - verification of committed S6 pattern-sorting units (her plan of 2026-12-12, step B).

It only reads the vault. It writes only under outputs/logs/s6check/ and a scratch copy under /tmp/s6check/.
Every count it prints or writes is computed here from the vault's files.

  prepare <unit>     B1 the two checks re-run on a scratch copy, B2 coverage, B3 the blind sample
                     -> <unit>__CHECKS.txt, <unit>__BLINDSHEET.md, <unit>__BLIND-TEMPLATE.csv
  compare <unit>     B4 the blind codes (<unit>__BLIND.csv) against the vault's CLASSIFY -> <unit>__DISAGREE.csv
  proof <unit>       B5 <unit>__PROOF.md from CHECKS, BLIND, ADJUDICATE (every disagreement must be ruled)
  A unit written with -R2 at its end (S6-CH04-2022-R2) is the second round of that unit (her plan of 2026-12-28, C1):
                     the same committed unit, a new seed, no row of the first sample, the blind codes compared with
                     the vault's codes as they stand now (after the corrected codebook); both rounds' files are kept
  table              the verification table over every unit that has a PROOF (step G2), as markdown to stdout
"""
import csv, json, math, os, random, re, shutil, subprocess, sys

VAULT = os.environ.get("CHE_VAULT", "/home/claude/vault")
ENV = "/home/claude/che_env.json"
S6 = "/mnt/project/che_s6.py"
GATE = "/home/claude/che_gate.py"
OUT = os.path.join(json.load(open(ENV))["outputs"], "logs", "s6check")
SEED_BASE = 20261212  # the seed of a unit is SEED_BASE * 100 + its chapter number (+ part); written into every file


def rd(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def base(unit):
    return re.sub(r"-R\d+$", "", unit)


def rnd(unit):
    m = re.search(r"-R(\d+)$", unit)
    return int(m.group(1)) if m else 1


def done_dir(unit):
    unit = base(unit)
    d = os.path.join(VAULT, "work", "done", unit + "-OTHER")
    if not os.path.isdir(d):
        sys.exit(f"REFUSED: {d} not found (unit not committed)")
    return d


def chapter_of(unit):
    m = re.match(r"S6-CH(\d\d)(?:-(\d+))?", unit)
    if not m:
        sys.exit("REFUSED: unit must be S6-CH<cc> or S6-CH<cc>-<part>")
    return m.group(1), int(m.group(2) or 0)


def seed_of(unit):
    cc, part = chapter_of(unit)
    return SEED_BASE * 100 + int(cc) * 10 + part + 1000000 * (rnd(unit) - 1)


def run(cmd, env=None):
    p = subprocess.run(cmd, capture_output=True, text=True, env=env)
    return (p.stdout + p.stderr).strip()


def scratch_checks(unit):
    """B1: re-run che_s6.py check and che_gate.py check on a scratch copy of the vault in which this unit's
    CLASSIFY and ERRATA rows are taken back out and its part files put back, as they stood before the commit."""
    unit = base(unit)
    d = done_dir(unit)
    root = f"/tmp/s6check/{unit}"
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(root)
    sv = os.path.join(root, "vault")
    shutil.copytree(VAULT, sv, ignore=shutil.ignore_patterns("done"))
    os.makedirs(os.path.join(sv, "work"), exist_ok=True)
    cls = rd(os.path.join(d, f"{unit}__CLASSIFY.csv"))
    ids = {r["instance_id"] for r in cls}
    # take this unit's rows back out of the scratch CLASSIFY (rows of the same id and rule_version)
    p = os.path.join(sv, "j", "CLASSIFY.csv")
    with open(p, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    hdr = rows[0]
    keep = [hdr] + [r for r in rows[1:] if r[0] not in ids]  # each row is classified once, by one unit
    removed = len(rows) - len(keep)
    with open(p, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(keep)
    erp = os.path.join(d, f"{unit}__ERRATA.csv")
    if os.path.exists(erp):
        er = rd(erp)
        eids = {r.get("erratum_id") for r in er}
        p2 = os.path.join(sv, "l1", "ERRATA.csv")
        with open(p2, newline="", encoding="utf-8") as f:
            rows2 = list(csv.reader(f))
        h2 = rows2[0]
        k = h2.index("erratum_id") if "erratum_id" in h2 else 0
        rows2 = [h2] + [r for r in rows2[1:] if r[k] not in eids]
        with open(p2, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows(rows2)
    for fn in os.listdir(d):
        shutil.copy(os.path.join(d, fn), os.path.join(sv, "work", fn))
    env_json = json.load(open(ENV))
    env_json["vault"] = sv
    for k in ("outputs", "packs_dir", "logs_dir", "reports_dir"):
        env_json[k] = os.path.join(root, "out", k)
        os.makedirs(env_json[k], exist_ok=True)
    ej = os.path.join(root, "che_env.json")
    json.dump(env_json, open(ej, "w"))
    env = dict(os.environ, CHE_VAULT=sv, CHE_ENV=ej)
    a = run(["python3", S6, "check", "--unit", unit], env)
    b = run(["python3", GATE, "check", unit, "--stage", "OTHER"], env)
    return removed, a, b, len(cls)


def coverage(unit):
    unit = base(unit)
    d = done_dir(unit)
    todo = [r["instance_id"] for r in rd(os.path.join(d, f"{unit}__TODO.csv"))]
    dec = rd(os.path.join(d, f"{unit}__DECISIONS.csv"))
    cls = rd(os.path.join(d, f"{unit}__CLASSIFY.csv"))
    reg = {r["code"]: r for r in rd(os.path.join(VAULT, "j", "REGISTRY.csv"))}
    vault_cls = {(r["instance_id"], r["code"]) for r in rd(os.path.join(VAULT, "j", "CLASSIFY.csv"))}
    out = []
    dec_ids = [r["instance_id"] for r in dec]
    missing = [i for i in todo if i not in set(dec_ids)]
    extra = [i for i in dec_ids if i not in set(todo)]
    dup = len(dec_ids) - len(set(dec_ids))
    pending = [r["instance_id"] for r in dec if not r["code"].strip() or "PENDING" in r["code"]]
    codes = {r["code"] for r in cls} | {r["code"] for r in dec}
    unknown = sorted(c for c in codes if c not in reg)
    badstat = sorted(f"{c}:{reg[c]['status']}" for c in codes if c in reg and reg[c]["status"] != "VERIFIED")
    unmerged = [r["instance_id"] for r in cls if (r["instance_id"], r["code"]) not in vault_cls]
    out.append(("rows on the TODO list", len(todo)))
    out.append(("rows decided", len(dec_ids)))
    out.append(("TODO rows without a decision", len(missing)))
    out.append(("decisions not on the TODO list", len(extra)))
    out.append(("duplicate decisions", dup))
    out.append(("decisions PENDING or blank", len(pending)))
    out.append(("codes used (decisions and CLASSIFY)", len(codes)))
    out.append(("codes not in REGISTRY", len(unknown)))
    out.append(("codes not VERIFIED (DRAFT, ALIAS, SPLIT)", len(badstat)))
    out.append(("unit CLASSIFY rows", len(cls)))
    out.append(("unit CLASSIFY rows not in the vault's CLASSIFY", len(unmerged)))
    ok = not (missing or extra or dup or pending or unknown or badstat or unmerged) and len(todo) == len(dec_ids)
    detail = {"missing": missing, "extra": extra, "pending": pending, "unknown": unknown, "badstat": badstat,
              "unmerged": unmerged[:20]}
    return ok, out, detail, todo


def sheet_lines(unit):
    unit = base(unit)
    p = os.path.join(VAULT, "work", f"{unit}__SHEET.md")
    rows, topic = {}, ""
    for ln in open(p, encoding="utf-8"):
        if ln.startswith("### "):
            topic = ln[4:].strip()
        m = re.match(r"- (\S+) · ", ln)
        if m:
            s = ln.rstrip("\n")[2:]
            s = re.sub(r" · cand: .*?(?= · repeats|$)", "", s)
            s = re.sub(r" · now [A-Z0-9-]+", "", s)
            rows[m.group(1)] = (topic, s)
    return rows


def prepare(unit):
    os.makedirs(OUT, exist_ok=True)
    cc, _ = chapter_of(unit)
    removed, a, b, ncls = scratch_checks(unit)
    ok_cov, cov, detail, todo = coverage(unit)
    a_pass = "CHECK PASS" in a
    b_pass = "CHECK PASS" in b
    seed = seed_of(unit)
    n = max(8, math.ceil(0.10 * len(todo)))
    pool = sorted(todo)
    for k in range(1, rnd(unit)):                 # a later round never repeats a row of an earlier sample
        prev = base(unit) + (f"-R{k}" if k > 1 else "")
        gone = {r["instance_id"] for r in rd(os.path.join(OUT, f"{prev}__BLIND-TEMPLATE.csv"))}
        pool = [i for i in pool if i not in gone]
    sample = sorted(random.Random(seed).sample(pool, min(n, len(pool))))
    with open(os.path.join(OUT, f"{unit}__CHECKS.txt"), "w") as f:
        f.write(f"unit {unit}\nscratch: this unit's {removed} CLASSIFY rows taken back out, part files restored\n")
        f.write(f"B1 che_s6.py check: {'PASS' if a_pass else 'FAIL'}\n  {a.splitlines()[-1] if a else ''}\n")
        f.write(f"B1 che_gate.py check: {'PASS' if b_pass else 'FAIL'}\n  " + " | ".join(
            l.strip() for l in b.splitlines() if "CHECK" in l or "validate" in l)[:400] + "\n")
        f.write(f"B2 coverage: {'PASS' if ok_cov else 'FAIL'}\n")
        for k, v in cov:
            f.write(f"  {k}: {v}\n")
        for k, v in detail.items():
            if v:
                f.write(f"  {k}: {v}\n")
        f.write(f"B3 seed {seed} · leader rows {len(todo)} · sample {len(sample)} (10% rounded up, at least 8)\n")
        f.write("  " + " ".join(sample) + "\n")
    # the blind sheet: the chapter's VERIFIED codebook (no use counts) and the sampled rows without decisions
    reg = [r for r in rd(os.path.join(VAULT, "j", "REGISTRY.csv")) if r["chapter"] == cc and r["status"] == "VERIFIED"]
    sl = sheet_lines(unit)
    with open(os.path.join(OUT, f"{unit}__BLINDSHEET.md"), "w", encoding="utf-8") as f:
        f.write(f"# {unit} blind sheet · seed {seed} · {len(sample)} rows · decisions hidden\n\n")
        f.write("Code each row by the CHE-10 §3 test with one VERIFIED code below (or NONE if no code passes the test).\n")
        f.write("`python3 /mnt/project/che_s6.py lines <id>` prints a row's scoring lines.\n\n## Codebook\n")
        for r in reg:
            f.write(f"- {r['code']} · {r['q_type']} · {r['family']} · {r['name']} · {r['asks_you_to']} · skeleton: {r['skeleton']}\n")
        f.write("\n## Rows\n")
        for i in sample:
            t, s = sl.get(i, ("?", i + " · (not found on the sheet)"))
            f.write(f"- [{t}] {s}\n")
    with open(os.path.join(OUT, f"{unit}__BLIND-TEMPLATE.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["instance_id", "blind_code", "confidence", "reason"])
        for i in sample:
            w.writerow([i, "", "", ""])
    print(f"{unit}: B1 che_s6 {'PASS' if a_pass else 'FAIL'} · B1 gate {'PASS' if b_pass else 'FAIL'} · "
          f"B2 coverage {'PASS' if ok_cov else 'FAIL'} ({len(todo)} on TODO, {len(todo) - len(detail['missing'])} decided) · "
          f"B3 seed {seed}, sample {len(sample)}")


def first_codes(unit):
    if rnd(unit) > 1:                             # round 2: the codes in the vault now
        import importlib.util
        sp = importlib.util.spec_from_file_location("pyqkit", os.environ.get("CHE_KIT", "/home/claude/pyqkit.py"))
        kit = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(kit)
        return {r["instance_id"]: r["code"] for r in kit.table(VAULT, "j/CLASSIFY.csv")}   # ERRATA applied
    d = done_dir(unit)
    return {r["instance_id"]: r["code"] for r in rd(os.path.join(d, f"{unit}__DECISIONS.csv"))}


def compare(unit):
    bl = rd(os.path.join(OUT, f"{unit}__BLIND.csv"))
    fc = first_codes(unit)
    dis = [r for r in bl if r["blind_code"].strip() != fc.get(r["instance_id"], "?")]
    with open(os.path.join(OUT, f"{unit}__DISAGREE.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["instance_id", "first_code", "blind_code", "blind_reason"])
        for r in dis:
            w.writerow([r["instance_id"], fc.get(r["instance_id"], "?"), r["blind_code"], r["reason"]])
    agree = len(bl) - len(dis)
    print(f"{unit}: blind {len(bl)} · agree {agree} · disagree {len(dis)} · agreement {100.0 * agree / len(bl):.1f}%")


def proof(unit):
    checks = open(os.path.join(OUT, f"{unit}__CHECKS.txt")).read()
    bl = rd(os.path.join(OUT, f"{unit}__BLIND.csv"))
    dis = rd(os.path.join(OUT, f"{unit}__DISAGREE.csv"))
    adp = os.path.join(OUT, f"{unit}__ADJUDICATE.csv")
    adj = {r["instance_id"]: r for r in rd(adp)} if os.path.exists(adp) else {}
    unruled = [r["instance_id"] for r in dis if r["instance_id"] not in adj]
    if unruled:
        sys.exit(f"REFUSED: disagreements without a ruling: {unruled}")
    if not os.path.exists(adp):
        with open(adp, "w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerow(
                ["instance_id", "first_code", "blind_code", "ruling_code", "first_was", "reason", "evidence"])
    fixes = [r for r in adj.values() if r["first_was"].strip().lower() == "wrong"]
    agree = len(bl) - len(dis)
    seed = re.search(r"B3 seed (\d+)", checks).group(1)
    allpass = all(x in checks for x in ("che_s6.py check: PASS", "che_gate.py check: PASS", "B2 coverage: PASS"))
    with open(os.path.join(OUT, f"{unit}__PROOF.md"), "w", encoding="utf-8") as f:
        f.write(f"# {unit} · S6 verification proof\n\n")
        f.write(f"- Seed: {seed} (Python random.Random(seed).sample over the sorted TODO ids)\n")
        f.write(f"- Sample size: {len(bl)}\n- Agreement: {agree} of {len(bl)} = {100.0 * agree / len(bl):.1f}%\n")
        f.write(f"- Disagreements: {len(dis)} · first decision ruled wrong: {len(fixes)}\n")
        f.write(f"- Checks: {'all PASS' if allpass else 'NOT ALL PASS'}\n\n## Check results\n```\n{checks}```\n\n")
        f.write("## Disagreements and rulings (CHE-10 §3 test)\n")
        if not dis:
            f.write("None.\n")
        for r in dis:
            a = adj[r["instance_id"]]
            f.write(f"- {r['instance_id']}: first {r['first_code']}, blind {r['blind_code']} -> ruling {a['ruling_code']} "
                    f"(first decision {a['first_was']}). {a['reason']} Evidence: {a['evidence']}\n")
    print(f"{unit}: PROOF written · sample {len(bl)} · agreement {100.0 * agree / len(bl):.1f}% · disagreements {len(dis)} · "
          f"fixes {len(fixes)} · checks {'PASS' if allpass else 'FAIL'}")


def table():
    print("| Unit | Rows on TODO | Decided | Sample | Agreement | Disagreements | Fixes | Checks |")
    print("|---|---|---|---|---|---|---|---|")
    for fn in sorted(os.listdir(OUT)):
        if not fn.endswith("__PROOF.md"):
            continue
        u = fn[:-len("__PROOF.md")]
        t = open(os.path.join(OUT, fn)).read()
        c = open(os.path.join(OUT, f"{u}__CHECKS.txt")).read()
        g = lambda pat, s: re.search(pat, s).group(1)
        print(f"| {u} | {g(r'rows on the TODO list: (\d+)', c)} | {g(r'rows decided: (\d+)', c)} | "
              f"{g(r'Sample size: (\d+)', t)} | {g(r'Agreement: (.*)', t)} | {g(r'Disagreements: (\d+)', t)} | "
              f"{g(r'ruled wrong: (\d+)', t)} | {g(r'Checks: (.*)', t)} |")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd in ("prepare", "compare", "proof") and len(sys.argv) == 3:
        globals()[cmd](sys.argv[2])
    elif cmd == "table":
        table()
    else:
        sys.exit(__doc__)
