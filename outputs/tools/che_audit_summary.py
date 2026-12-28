#!/usr/bin/env python3
"""che_audit_summary.py - outputs/logs/s6audit/SUMMARY.md: what the five-year audit of 2026-12-28 ruled and changed, per
chapter, computed from CH<nn>__RULINGS.csv, PAIRS-CH<nn>.csv and the vault's ERRATA (units S6-CH<nn>-AUD, -2022P, -2022G)."""
import csv, importlib.util, os, re
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("che_audit", os.path.join(HERE, "che_audit.py")); A = importlib.util.module_from_spec(s); s.loader.exec_module(A)
inst, cls, reg = A.load()
W = os.path.join(A.V, "work")
P = os.path.join(os.path.dirname(A.OUT), "s6pairs")


def part(unit, kind):
    """a committed unit's part file (work/done/<unit>-OTHER) or, for the registry copies, work/"""
    for d in (os.path.join(W, "done", unit + "-OTHER"), W):
        f = os.path.join(d, f"{unit}__{kind}.csv")
        if os.path.exists(f):
            return A.rd(f)
    return []


ch = {}
for cc in A.CHAPTERS:
    for u in ("AUD", "2022P", "2022G"):
        E = [e for e in part(f"S6-CH{cc}-{u}", "ERRATA") if e["file"].endswith("CLASSIFY.csv") and e["field"] == "code"]
        if E:
            ch[(cc, u)] = E
o = ["# Five-year audit of the pattern codes · 2022 to 2026 and the sample paper · B07", "_Written by outputs/tools/che_audit_summary.py; every number computed._", "",
     "Each chapter was read by a fresh reader; the rulings with their reasons are in CH<nn>__RULINGS.csv, the row pairs in outputs/logs/s6pairs/PAIRS-CH<nn>.csv.", "",
     "| Chapter | Same question, other codes | Close code pairs | Close row pairs on file | Codes used once | Look-alike names | Loose repeat groups read (no 2022 row) | Rows that changed code in the audit | of them by year | New codes | Codes merged |", "|---|---|---|---|---|---|---|---|---|---|---|"]
tot = Counter()
moves = []
for cc in A.CHAPTERS:
    R = A.rd(os.path.join(A.OUT, f"CH{cc}__RULINGS.csv")); c = Counter((r["kind"], r["ruling"]) for r in R)
    k = lambda x: ", ".join(f"{n} {b}" for (a, b), n in sorted(c.items()) if a == x) or "none"
    pp = A.rd(os.path.join(P, f"PAIRS-CH{cc}.csv")); E = ch.get((cc, "AUD"), [])
    rows = {e["row_id"] for e in E}
    yrs = Counter(str(inst[i]["year"]).replace("2027", "sample paper") for i in rows)
    before = {r["code"]: r["status"] for r in part(f"S6-CH{cc}-AUD", "REGISTRY-BEFORE")}
    touched = {e["new"] for e in E} | {e["old"] for e in E}
    new = sorted(c for c in touched if before and c not in before)
    al = sorted(c for c in touched if reg[c]["status"] == "ALIAS")
    o.append(f"| {cc} | {k('identical')} | {k('close')} | {len(pp)} | {k('once')} | {k('look-alike')} | {k('loose-group')} | {len(rows)} | {', '.join(f'{y}: {n}' for y, n in sorted(yrs.items())) or 'none'} | {', '.join(new) or 'none'} | {', '.join(al) or 'none'} |")
    tot["pairs"] += len(pp); tot["rows"] += len(rows); tot["new"] += len(new); tot["al"] += len(al); tot["loose"] += sum(n for (a, b), n in c.items() if a == "loose-group"); tot["rul"] += len(R)
    g = defaultdict(list)
    for e in E:
        g[(e["old"], e["new"])].append(e["row_id"])
    for (a, b), ids in sorted(g.items()):
        moves.append(f"- {a} → {b} ({reg[b]['name']}): {', '.join(sorted(set(ids)))}")
o += ["", f"Totals: {tot['rul']} rulings, {tot['pairs']} close row pairs on file, {tot['loose']} loose groups read, {tot['rows']} rows changed code, {tot['new']} new codes, {tot['al']} codes merged.", "", "## Every row that changed code in the audit"] + moves
o += ["", "## Changes made while 2022 was sorted (before the audit)"]
for (cc, u), E in sorted(ch.items()):
    if u != "AUD":
        o.append(f"- S6-CH{cc}-{u}: " + "; ".join(sorted({f"{e['row_id']} {e['old']} → {e['new']}" for e in E})))
open(os.path.join(A.OUT, "SUMMARY.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
print("\n".join(o[5:22]))
