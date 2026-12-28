#!/usr/bin/env python3
"""che_twists.py - the twist map: how the board has reshaped each pattern (her prompt of 2026-12-28, step C3).
What the board has done, never what it might do. Read only on the vault.

  python3 che_twists.py sheet --chapter 08     every pattern of the chapter asked in two or more board years, with all its
                                               questions in full -> /home/claude/render/S6/TWIST-CH08.md
  python3 che_twists.py check --chapter 08     the reader's outputs/logs/s6twists/CH08__SHAPES.csv: every question of every
                                               pattern in exactly one shape, twist names, lengths; PASS or FAIL
  python3 che_twists.py blind --chapter 08     a blind sample of 10 % of the shapes, at least 8 -> CH08__BLINDSHEET.md and
                                               __BLIND-TEMPLATE.csv (same folder)
  python3 che_twists.py compare --chapter 08   __BLIND.csv against the first labels -> __DISAGREE.csv
  python3 che_twists.py build                  outputs/reports/CHE-TWISTS.csv (years and marks computed) and one page per
                                               chapter, outputs/instructor/CHE/teacher/CH<nn>-TWISTS.md, under 25 KB
  python3 che_twists.py verify                 the built files against the vault: ids exist, carry the code, years, marks

SHAPES columns: code, shape, given, asked, twist, instance_ids (origin rows, " ; " between them). A board year is a year
whose main, compartment or Term 2 papers asked the pattern; the 2027 sample paper is shown where it asks it, and is not a
board year. A copy of a question in a sibling set (shuffle) belongs to its origin's shape and is not listed.
"""
import argparse, csv, importlib.util, json, math, os, random, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("che_full", os.path.join(HERE, "che_full.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
K, V = F.K, F.V
OUTS = json.load(open("/home/claude/che_env.json"))["outputs"]
OUT = os.path.join(OUTS, "logs", "s6twists")
PAGES = os.path.join(OUTS, "instructor", "CHE", "teacher")
REPORT = os.path.join(OUTS, "reports", "CHE-TWISTS.csv")
TWISTS = ["straight", "reversed", "data-form", "disguised", "combined", "condition-changed", "reason-asked",
          "find-the-error", "extra-step", "other"]
COLS = ["code", "shape", "given", "asked", "twist", "instance_ids"]
FULL = ["code", "shape", "what is given", "what is asked", "twist", "instance_ids", "years", "marks"]
BOARD = ("MAIN", "COMPT", "T2")
CAP = 25 * 1024
SEED = 20261228


def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load():
    inst = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    reg = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
    syl = {r["topic_id"]: r for r in K.table(V, "j/SYLLABUS.csv")}
    use = defaultdict(list)
    for i, c in cls.items():
        r = inst.get(i)
        if r and r["rel"] == "origin" and r.get("vi_alt") != "y":
            use[c].append(r)
    byears = defaultdict(set)
    for i, c in cls.items():
        r = inst.get(i)
        if r and r["exam"] in BOARD:
            byears[c].add(str(r["year"]))
    return inst, cls, reg, syl, use, byears


def patterns(cc, L):
    _, _, reg, syl, use, byears = L
    return [c for c in sorted(reg) if reg[c]["chapter"] == cc and reg[c]["status"] == "VERIFIED" and len(byears[c]) >= 2]


def okey(r):
    return (-int(r["year"]), {"MAIN": 0, "T2": 0, "COMPT": 1, "SQP": 2}.get(r["exam"], 3), r["instance_id"])


def ref(r):
    if r["exam"] == "SQP":
        return f"{r['year']} sample paper Q{int(r['q_no'])}"
    return f"{r['year']}{' compartment' if r['exam'] == 'COMPT' else ''} {r['paper_code']} Q{int(r['q_no'])}"


def places(R, keep):
    """The newest `keep` questions, grouped by year: 2026 56/1/1 Q3, 56/2/1 Q4; 2025C 56/S/1 Q2; +3 more (a shared passage counts once)."""
    seen = []
    for r in R:
        y = f"{r['year']} sample paper" if r["exam"] == "SQP" else f"{r['year']}{'C' if r['exam'] == 'COMPT' else ''}"
        x = (y, f"Q{int(r['q_no'])}" if r["exam"] == "SQP" else f"{r['paper_code']} Q{int(r['q_no'])}")
        if x not in seen:
            seen.append(x)
    g = defaultdict(list)
    for y, q in seen[:keep]:
        g[y].append(q)
    out = [f"{y} {', '.join(q)}" for y, q in g.items()]
    return "; ".join(out + ([f"+{len(seen) - keep}"] if len(seen) > keep else []))


def marks(r):
    return r["marks_part"] or (f"in {r['q_marks_printed']}" if r["q_marks_printed"] else "")


def show(r):
    s = f"  - {r['instance_id']} · {marks(r)} · {' '.join(r['stem'].split())}"
    if r["options"]:
        s += f" · OPTIONS {' '.join(r['options'].split())}"
    return s


def sheet(cc):
    L = load()
    _, _, reg, _, use, byears = L
    P = patterns(cc, L)
    o = [f"# Twist map · chapter {cc} · {len(P)} patterns asked in two or more board years · {sum(len(use[c]) for c in P)} questions", ""]
    for c in P:
        g = reg[c]
        o.append(f"## {c} [{g['q_type']}] {g['name']} · years {' '.join(sorted(byears[c]))}")
        o.append(f"{g['asks_you_to']} · skeleton: {g['skeleton']}")
        o += [show(r) for r in sorted(use[c], key=okey)]
        o.append("")
    p = f"/home/claude/render/S6/TWIST-CH{cc}.md"
    open(p, "w", encoding="utf-8").write("\n".join(o))
    print(f"TWIST CH{cc}: {len(P)} patterns, {sum(len(use[c]) for c in P)} questions -> {p} ({os.path.getsize(p) // 1024} KB)")


def check(cc, quiet=False):
    L = load()
    _, _, reg, _, use, _ = L
    P = patterns(cc, L)
    R = rd(os.path.join(OUT, f"CH{cc}__SHAPES.csv"))
    bad = []
    if list(R[0].keys()) != COLS:
        bad.append(f"columns {list(R[0].keys())}")
    seen = defaultdict(Counter)
    for r in R:
        if r["twist"] not in TWISTS:
            bad.append(f"{r['code']}: twist '{r['twist']}'")
        for f, n in (("shape", 60), ("given", 110), ("asked", 90)):
            if not r[f].strip() or len(r[f]) > n:
                bad.append(f"{r['code']}: {f} is {len(r[f])} characters (1 to {n})")
        for i in r["instance_ids"].split(" ; "):
            seen[r["code"]][i.strip()] += 1
    for c in P:
        want = {r["instance_id"] for r in use[c]}
        have = seen.get(c, Counter())
        if set(have) != want:
            bad.append(f"{c}: missing {sorted(want - set(have))[:4]} extra {sorted(set(have) - want)[:4]}")
        bad += [f"{c}: {i} in {n} shapes" for i, n in have.items() if n > 1]
    bad += [f"{c}: not a pattern of this list" for c in seen if c not in P]
    dup = Counter((r["code"], r["shape"]) for r in R)
    bad += [f"{k}: shape named twice" for k, n in dup.items() if n > 1]
    t = Counter(r["twist"] for r in R)
    print(f"TWIST CH{cc}: {'FAIL' if bad else 'PASS'} · {len(P)} patterns · {len(R)} shapes · " + ", ".join(f"{k} {t[k]}" for k in TWISTS if t[k]))
    for b in bad[:15]:
        print("   -", b)
    return not bad


def blind(cc, sfx=""):
    """sfx "-2": a second, fresh sample from the shapes the first sample did not hold (files CH<cc>-2__BLINDSHEET.md and so on)."""
    L = load()
    inst, _, reg, _, use, byears = L
    R = rd(os.path.join(OUT, f"CH{cc}__SHAPES.csv"))
    n = min(len(R), max(8, math.ceil(0.10 * len(R))))
    seed = SEED * 100 + int(cc) + (50 if sfx else 0)
    before = {(r["code"], r["instance_ids"]) for r in rd(os.path.join(OUT, f"CH{cc}__BLIND-TEMPLATE.csv"))} if sfx else set()
    pool = [i for i, r in enumerate(R) if (r["code"], r["instance_ids"]) not in before]
    pick = sorted(random.Random(seed).sample(pool, n))
    cc = cc + sfx
    o = [f"# Blind twist sample · chapter {cc} · seed {seed} · {n} of {len(R)} shapes · first labels hidden", ""]
    with open(os.path.join(OUT, f"CH{cc}__BLIND-TEMPLATE.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["n", "code", "instance_ids", "blind_twist", "reason"])
        for k, i in enumerate(pick, 1):
            r = R[i]
            w.writerow([k, r["code"], r["instance_ids"], "", ""])
            g = reg[r["code"]]
            ids = [x.strip() for x in r["instance_ids"].split(" ; ")]
            o += [f"## {k} · {r['code']} [{g['q_type']}] {g['name']}", f"{g['asks_you_to']} · skeleton: {g['skeleton']}", "LABEL THIS SHAPE:"]
            o += [show(inst[x]) for x in ids]
            rest = [x for x in sorted(use[r["code"]], key=okey) if x["instance_id"] not in ids]
            o += ["The pattern's other questions, for comparison:"] + ([show(x) for x in rest] or ["  - none"]) + [""]
    open(os.path.join(OUT, f"CH{cc}__BLINDSHEET.md"), "w", encoding="utf-8").write("\n".join(o))
    with open(os.path.join(OUT, f"CH{cc}__FIRST.csv"), "w", newline="", encoding="utf-8") as f:   # the first labels as sampled
        w = csv.DictWriter(f, COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(R)
    print(f"TWIST CH{cc}: blind sample {n} of {len(pool)} shapes{' not sampled before' if sfx else ''} · seed {seed}")


def compare(cc, sfx=""):
    cc = cc + sfx
    first = os.path.join(OUT, f"CH{cc}__FIRST.csv")          # the labels as they stood when the sample was drawn
    R = {(r["code"], r["instance_ids"]): r for r in rd(first)}
    B = rd(os.path.join(OUT, f"CH{cc}__BLIND.csv"))
    D = []
    for b in B:
        r = R[(b["code"], b["instance_ids"])]
        if b["blind_twist"].strip() != r["twist"]:
            D.append({"n": b["n"], "code": b["code"], "instance_ids": b["instance_ids"], "first": r["twist"], "blind": b["blind_twist"],
                      "blind_reason": b["reason"], "ruling": "", "reason": ""})
    p = os.path.join(OUT, f"CH{cc}__DISAGREE.csv")
    old = {(d["code"], d["instance_ids"]): d for d in rd(p)} if os.path.exists(p) else {}
    for d in D:
        o = old.get((d["code"], d["instance_ids"]))
        if o:
            d["ruling"], d["reason"] = o["ruling"], o["reason"]
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["n", "code", "instance_ids", "first", "blind", "blind_reason", "ruling", "reason"], lineterminator="\n")
        w.writeheader()
        w.writerows(D)
    un = sum(1 for d in D if not d["ruling"])
    print(f"TWIST CH{cc}: blind {len(B)} · agree {len(B) - len(D)} · disagree {len(D)} · not ruled {un}")


def chapters():
    return sorted(m.group(1) for f in os.listdir(OUT) for m in [re.fullmatch(r"CH(\d\d)__SHAPES\.csv", f)] if m)


def build():
    L = load()
    inst, _, reg, syl, use, byears = L
    names = {}
    for s in syl.values():
        names.setdefault(s["chapter"], s["chapter_name"])
    rows = []
    for cc in chapters():
        R = rd(os.path.join(OUT, f"CH{cc}__SHAPES.csv"))
        by = defaultdict(list)
        for r in R:
            ids = sorted((x.strip() for x in r["instance_ids"].split(" ; ")), key=lambda i: okey(inst[i]))
            ys = sorted({str(inst[i]["year"]) for i in ids if inst[i]["exam"] in BOARD}, reverse=True)
            if any(inst[i]["exam"] == "SQP" for i in ids):
                ys = ["2027 sample paper"] + ys
            ms = sorted({m for m in (marks(inst[i]) for i in ids) if m}, key=lambda m: (m.startswith("in"), m))
            d = dict(zip(FULL, [r["code"], r["shape"], r["given"], r["asked"], r["twist"], " ; ".join(ids), " ".join(ys), " ; ".join(ms)]))
            d["_ids"] = ids
            by[r["code"]].append(d)
        for c in sorted(by):
            by[c].sort(key=lambda d: okey(inst[d["_ids"][0]]))
            rows += by[c]
        for turned, plain in ((99, 99), (99, 8), (99, 6), (99, 4), (99, 3), (99, 2), (99, 1), (8, 1), (5, 1), (3, 1), (2, 1), (1, 1)):
            o = [f"# Chemistry 2027 · Chapter {cc} {names.get(cc, '')} · how the board has reshaped each pattern", "",
                 f"{len(by)} patterns asked in two or more board years, {sum(len(v) for v in by.values())} shapes, newest first. "
                 "Each line: twist: what is given → what is asked (where: year, paper, question; C = compartment; +n = n more, all in CHE-TWISTS.csv). "
                 "It shows what the board has done, not what it will do."]
            for c in sorted(by):
                o += ["", f"**{reg[c]['name']}** [{c}]"]
                for d in by[c]:
                    w = places([inst[i] for i in d["_ids"]], plain if d["twist"] == "straight" else turned)
                    o.append(f"- {d['twist']}: {d['what is given']} → {d['what is asked']} ({w})")
            t = "\n".join(o) + "\n"
            if len(t.encode("utf-8")) < CAP:
                break
        os.makedirs(PAGES, exist_ok=True)
        open(os.path.join(PAGES, f"CH{cc}-TWISTS.md"), "w", encoding="utf-8").write(t)
        print(f"CH{cc}-TWISTS.md {len(t.encode('utf-8'))} bytes · {len(by)} patterns · {sum(len(v) for v in by.values())} shapes · up to {plain} places on a straight line, {turned} on a turned one")
    with open(REPORT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FULL, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    t = Counter(r["twist"] for r in rows)
    print(f"CHE-TWISTS.csv: {len({r['code'] for r in rows})} patterns · {len(rows)} shapes · " + ", ".join(f"{k} {t[k]}" for k in TWISTS if t[k]))


def verify():
    L = load()
    inst, cls, reg, syl, use, byears = L
    R = rd(REPORT)
    bad = []
    seen = defaultdict(set)
    for r in R:
        ids = r["instance_ids"].split(" ; ")
        for i in ids:
            if i not in inst:
                bad.append(f"{r['code']}: {i} does not exist")
            elif cls.get(i) != r["code"]:
                bad.append(f"{i} carries {cls.get(i)}, not {r['code']}")
            seen[r["code"]].add(i)
        ys = sorted({str(inst[i]["year"]) for i in ids if i in inst and inst[i]["exam"] in BOARD}, reverse=True)
        if [y for y in r["years"].replace("2027 sample paper ", "").replace("2027 sample paper", "").split()] != ys:
            bad.append(f"{r['code']} {r['shape']}: years {r['years']}")
    want = {c for cc in {c[3:5] for c in reg} for c in patterns(cc, L)
            if syl.get(reg[c]["topic_id"], {}).get("status") not in ("DELETED", "VERIFY-DEL")}
    miss = sorted(want - set(seen))
    if miss:
        bad.append(f"patterns asked in two or more board years without a shape: {miss[:6]}")
    for c in seen:
        if {r["instance_id"] for r in use[c]} != seen[c]:
            bad.append(f"{c}: its questions and its shapes' questions differ")
    over = [f for f in os.listdir(PAGES) if f.endswith("-TWISTS.md") and os.path.getsize(os.path.join(PAGES, f)) >= CAP]
    if over:
        bad.append(f"pages over 25 KB: {over}")
    print(f"TWISTS VERIFY {'FAIL' if bad else 'PASS'} · {len(R)} rows · {len(seen)} patterns of {len(want)} · {sum(len(v) for v in seen.values())} questions")
    for b in bad[:12]:
        print("   -", b)
    return not bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["sheet", "check", "blind", "compare", "build", "verify"])
    ap.add_argument("--chapter")
    ap.add_argument("--again", action="store_true", help="blind and compare: the second, fresh sample")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    if a.cmd in ("build", "verify"):
        r = build() if a.cmd == "build" else verify()
        sys.exit(0 if a.cmd == "build" or r else 1)
    for cc in ([a.chapter.zfill(2)] if a.chapter else ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "12"]):
        r = globals()[a.cmd](cc, "-2") if a.again else globals()[a.cmd](cc)
        if r is False:
            sys.exit(1)
