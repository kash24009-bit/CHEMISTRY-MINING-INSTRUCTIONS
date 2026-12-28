#!/usr/bin/env python3
"""che_audit.py - the five-year audit of the pattern codes (her prompt of 2026-12-28, step C2). Read only on the vault.

  python3 che_audit.py sheet --chapter 02      the audit worksheet of one chapter -> /home/claude/render/S6/AUDIT-CH02.md
                                               and the list of what must be ruled -> outputs/logs/s6audit/CH02__TODO.csv
  python3 che_audit.py check [--chapter 02]    every TODO line has a ruling with a reason in CH02__RULINGS.csv, and the
                                               vault agrees with it as it stands now; PASS or FAIL per chapter
  python3 che_audit.py counts                  repeated questions and how many differ, before 2022 and with 2022

CH<nn>__RULINGS.csv columns: kind, codes, rows, ruling, reason. Kinds and what one line covers:
  identical    a question asked in more than one paper (the same final demand, word for word) whose askings do not
               carry the same set of codes; rows = the askings; ruling: same (now one set) or different (why it is right)
  close        two codes whose rows have close wording (che_pairs.py); codes = "A | B"; ruling: different or same.
               The rulings of single row pairs stand in outputs/logs/s6pairs/PAIRS-CH<nn>.csv
  once         a code used by one question only; ruling: keep or merge
  look-alike   two codes of one q_type whose names share half their words; ruling: keep or merge
  loose-group  a repeat group of che_s6.py that is not word for word (S6-GROUPS.csv); ruling: right or split
  note         any other point ruled (free text in codes and rows)
An "asked item" is one printed part label of one paper: its -d1, -d2 rows (separate demands of one unlabelled stem)
count together, so a question's set of codes is compared, not one row's code.
"""
import argparse, csv, importlib.util, json, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("che_pairs", os.path.join(HERE, "che_pairs.py"))
P = importlib.util.module_from_spec(_s)
_s.loader.exec_module(P)
K, V, S6 = P.K, P.V, P.S6
OUT = os.path.join(json.load(open("/home/claude/che_env.json"))["outputs"], "logs", "s6audit")
COLS = ["kind", "codes", "rows", "ruling", "reason"]
CHAPTERS = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "12"]


def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load():
    inst = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    reg = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
    return inst, cls, reg


def demand(r):
    """the final demand of a row's text: what stands after its last part label, without figure pointers and (sic)"""
    t = re.sub(r"\[[^\]]*\bF-[^\]]*\]", "", r["stem"])
    t = re.sub(r"\(sic[^)]*\)", "", t)
    p = re.split(r"\((?:[a-h]|[ivx]+|[IVX]+|\d)\)\s+", t)
    x = p[-1] if len(p[-1].split()) >= 3 else t
    z = lambda s: re.sub(r"[\s.,:;?!'\"“”’\-–]+", "", s).lower()
    return z(x) + "|" + z(r["options"])


def repeats(inst, cls, years=None):
    """groups of asked items with one final demand, asked in two or more papers"""
    items = defaultdict(list)
    for r in inst.values():
        if r["rel"] == "origin" and r.get("vi_alt") != "y" and r["instance_id"] in cls and (years is None or str(r["year"]) in years):
            items[(r["paper_id"], r["q_no"], r["side"], re.sub(r"-?d\d+$", "", r["part"]))].append(r)
    g = defaultdict(list)
    for k, rs in items.items():
        rs.sort(key=lambda r: r["instance_id"])
        g[(rs[0]["chapter"], demand(rs[0]))].append((k, frozenset(cls[r["instance_id"]] for r in rs), [r["instance_id"] for r in rs]))
    return {k: v for k, v in g.items() if len({x[0][0] for x in v}) > 1}


def differing(G):
    return {k: v for k, v in G.items() if len({x[1] for x in v}) > 1}


def uses(inst, cls):
    u = defaultdict(list)
    for i, c in cls.items():
        if i in inst and inst[i]["rel"] == "origin" and inst[i].get("vi_alt") != "y":
            u[c].append(i)
    return u


def loose(inst):
    g = defaultdict(list)
    for r in rd(os.path.join(V, "work", "S6-GROUPS.csv")):
        g[r["group_id"]].append(r)
    return {k: [r["instance_id"] for r in v] for k, v in g.items() if any(r["how"] != "exact" for r in v)}


def todo(cc, inst, cls, reg):
    T = []
    for k, v in sorted(differing(repeats(inst, cls)).items(), key=lambda kv: kv[1][0][2]):
        if k[0] == cc:
            T.append({"kind": "identical", "codes": " / ".join(" + ".join(sorted(x[1])) for x in v),
                      "rows": " ; ".join(" + ".join(x[2]) for x in v)})
    by = Counter()
    for x in P.waiting(P.pairs(cc)):
        by[tuple(sorted((x["code_a"], x["code_b"])))] += 1
    for (a, b), n in sorted(by.items()):
        T.append({"kind": "close", "codes": f"{a} | {b}", "rows": f"{n} row pairs, PAIRS-CH{cc}.csv"})
    u = uses(inst, cls)
    codes = sorted(c for c, g in reg.items() if g["chapter"] == cc and g["status"] == "VERIFIED")
    for c in codes:
        if len(u[c]) == 1:
            T.append({"kind": "once", "codes": c, "rows": u[c][0]})
    for i, x in enumerate(codes):
        for y in codes[i + 1:]:
            tx, ty = S6.toks(reg[x]["name"]), S6.toks(reg[y]["name"])
            if reg[x]["q_type"] == reg[y]["q_type"] and tx and len(tx & ty) / len(tx | ty) >= 0.5:
                T.append({"kind": "look-alike", "codes": f"{x} | {y}", "rows": f"{len(u[x])} and {len(u[y])} uses"})
    for gid, ids in sorted(loose(inst).items()):
        if inst[ids[0]]["chapter"] == cc and not any(str(inst[i]["year"]) == "2022" for i in ids):
            T.append({"kind": "loose-group", "codes": gid, "rows": " ; ".join(ids)})
    return T


def sheet(cc):
    inst, cls, reg = load()
    T = todo(cc, inst, cls, reg)
    u = uses(inst, cls)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"CH{cc}__TODO.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["kind", "codes", "rows"], lineterminator="\n")
        w.writeheader()
        w.writerows(T)
    line = lambda i: f"  - {i} ({inst[i]['marks_part'] or inst[i]['q_marks_printed']}) [{cls.get(i, '?')}] {' '.join(inst[i]['stem'].split())}" + (
        f" · OPTIONS {' '.join(inst[i]['options'].split())}" if inst[i]["options"] else "")
    g_ = lambda c: f"- {c} [{reg[c]['q_type']}] {reg[c]['name']} · {reg[c]['asks_you_to']} · skeleton: {reg[c]['skeleton']} · used by {len(u[c])}"
    L = [f"# Five-year audit · chapter {cc} · 2022 to 2026 and the sample paper", ""]
    n = Counter(t["kind"] for t in T)
    L += ["To rule: " + ", ".join(f"{k} {v}" for k, v in n.items()), ""]
    L += ["## Codebook (VERIFIED)"] + [g_(c) for c in sorted(reg) if reg[c]["chapter"] == cc and reg[c]["status"] == "VERIFIED"] + [""]
    L.append("## 1 · identical: one final demand, different sets of codes")
    for t in T:
        if t["kind"] == "identical":
            L.append(f"### {t['codes']}")
            for it in t["rows"].split(" ; "):
                for i in it.split(" + "):
                    L.append(line(i))
    L += ["", "## 2 · close: codes with close wording (rows in full)"]
    by = defaultdict(set)
    for x in P.waiting(P.pairs(cc)):
        k = tuple(sorted((x["code_a"], x["code_b"])))
        by[k] |= {x["row_a"], x["row_b"]}
    for (a, b), ids in sorted(by.items()):
        L.append(f"### {a} | {b}")
        for i in sorted(ids, key=lambda i: (cls[i], i)):
            L.append(line(i))
    L += ["", "## 3 · once: codes used by one question"]
    L += [f"- {t['codes']} {reg[t['codes']]['name']}\n{line(t['rows'])}" for t in T if t["kind"] == "once"]
    L += ["", "## 4 · look-alike names"]
    L += [f"- {t['codes']} · {t['rows']} · '{reg[t['codes'][:9]]['name']}' and '{reg[t['codes'][-9:]]['name']}'" for t in T if t["kind"] == "look-alike"]
    L += ["", "## 5 · loose repeat groups with no 2022 row (joined by script although not word for word)"]
    for t in T:
        if t["kind"] == "loose-group":
            L.append(f"### {t['codes']}")
            L += [line(i) for i in t["rows"].split(" ; ")]
    note = os.path.join(OUT, "NOTES-FOR-AUDIT.md")
    if os.path.exists(note):
        s = open(note, encoding="utf-8").read()
        m = re.search(rf"## Chapter {cc}\n(.*?)(?=\n## |\Z)", s, re.S)
        if m:
            L += ["", "## 6 · notes left by the sorting of 2022"] + m.group(1).strip().split("\n")
    p = f"/home/claude/render/S6/AUDIT-CH{cc}.md"
    open(p, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"AUDIT CH{cc}: {', '.join(f'{k} {v}' for k, v in n.items())} -> {p} ({os.path.getsize(p) // 1024} KB)")


def check(chapters):
    inst, cls, reg = load()
    ok_all = True
    D = differing(repeats(inst, cls))
    un = P.waiting(P.pairs())
    for cc in chapters:
        bad = []
        tp, rp = os.path.join(OUT, f"CH{cc}__TODO.csv"), os.path.join(OUT, f"CH{cc}__RULINGS.csv")
        if not (os.path.exists(tp) and os.path.exists(rp)):
            print(f"AUDIT CH{cc}: FAIL · no rulings file")
            ok_all = False
            continue
        R = rd(rp)
        if list(R[0].keys()) != COLS:
            bad.append(f"columns {list(R[0].keys())}")
        allowed = {"identical": {"same", "different"}, "close": {"same", "different"}, "once": {"keep", "merge"},
                   "look-alike": {"keep", "merge"}, "loose-group": {"right", "split"}}
        for r in R:
            if r["kind"] in allowed and r["ruling"] not in allowed[r["kind"]]:
                bad.append(f"{r['kind']} {r['codes']}: ruling '{r['ruling']}'")
            if not r["reason"].strip():
                bad.append(f"{r['kind']} {r['codes']}: no reason")
        have = {(r["kind"], r["codes"] if r["kind"] != "identical" else r["rows"]) for r in R}
        for t in rd(tp):
            if (t["kind"], t["codes"] if t["kind"] != "identical" else t["rows"]) not in have:
                bad.append(f"no ruling: {t['kind']} {t['codes'][:60]} {t['rows'][:60]}")
        ruled = {frozenset(r["rows"].split(" ; ")): r["ruling"] for r in R if r["kind"] == "identical"}
        for k, v in D.items():
            if k[0] == cc and ruled.get(frozenset(" + ".join(x[2]) for x in v)) != "different":
                bad.append(f"still differs without a written ruling 'different': {v[0][2][0]} …")
        for r in R:
            if r["kind"] in ("look-alike", "once") and r["ruling"] == "merge":
                cs = re.findall(r"CH-\d\d-\d{3}", r["codes"])
                if all(reg[c]["status"] == "VERIFIED" for c in cs):
                    bad.append(f"ruled merge but still VERIFIED: {r['codes']}")
        left = [x for x in un if x["chapter"] == cc]
        if left:
            bad.append(f"{len(left)} close pairs without a ruling on file")
        c = Counter((r["kind"], r["ruling"]) for r in R)
        print(f"AUDIT CH{cc}: {'FAIL' if bad else 'PASS'} · " + ", ".join(f"{k} {v} {n}" for (k, v), n in sorted(c.items())))
        for b in bad[:12]:
            print("   -", b)
        ok_all &= not bad
    return ok_all


def counts():
    inst, cls, _ = load()
    for lab, ys in (("2023 to 2026 and the sample paper", {str(r["year"]) for r in inst.values()} - {"2022"}), ("all years", None)):
        G = repeats(inst, cls, ys)
        D = differing(G)
        print(f"{lab}: {len(G)} questions asked in two or more papers; {len(D)} without one set of codes")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["sheet", "check", "counts"])
    ap.add_argument("--chapter")
    a = ap.parse_args()
    if a.cmd == "sheet":
        for c in ([a.chapter.zfill(2)] if a.chapter else CHAPTERS):
            sheet(c)
    elif a.cmd == "check":
        sys.exit(0 if check([a.chapter.zfill(2)] if a.chapter else CHAPTERS) else 1)
    else:
        counts()
