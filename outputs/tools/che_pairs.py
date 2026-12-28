#!/usr/bin/env python3
"""che_pairs.py - close wording, different codes (her prompt of 2026-12-28, step C; ported from English Core eng_pairs.py). Read only on the vault.

Lists every pair of origin rows of one chapter and one format group (MCQ / assertion-reason / written) whose stems
share 0.45 or more of their words (shared words / all words of the two, words of three letters or more, the same
word list che_s6.py uses for repeats) but which carry different codes, in any years. Parts of one question (same paper, same question number) are left out.

  python3 che_pairs.py [--chapter 08]            the pairs, printed (all chapters without --chapter)
  python3 che_pairs.py --chapter 08 --write      the pairs -> outputs/logs/s6pairs/PAIRS-CH08.csv, with empty
                                                 ruling and reason columns; rulings already written are kept
                                                 (a pair that now shares one code stays with ruling "same")
  python3 che_pairs.py --unruled                 pairs with no ruling on file, all chapters (0 lines = none)
  --year 2022                                    with any of the above: only pairs with a row of that year
  python3 che_pairs.py --chapter 08 --sheet F    a worksheet of the pairs still waiting for a ruling, grouped by the
                                                 two codes (both codes' names and skeletons, every row in full)
  python3 che_pairs.py --chapter 08 --apply F    rulings from F (code_a,code_b,row_a,row_b,ruling,reason): a line with
                                                 blank rows rules every waiting pair of the two codes, a line with rows
                                                 rules that pair alone; the reason is written on every pair

ruling: "same" (the pair was given one code) or "different" (kept apart); reason: one line, by the CHE-10 §3 test.
"""
import argparse, csv, importlib.util, json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("che_full", os.path.join(HERE, "che_full.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
K, V = F.K, F.V
_s = importlib.util.spec_from_file_location("che_s6", "/mnt/project/che_s6.py")
S6 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S6)
OUT = os.path.join(json.load(open("/home/claude/che_env.json"))["outputs"], "logs", "s6pairs")
COLS = ["row_a", "row_b", "overlap", "code_a", "code_b", "ruling", "reason"]
LIMIT = 0.45


def question(iid):
    """paper and question number: T2-2022-5611-Q05B-ii -> T2-2022-5611-Q05"""
    m = re.match(r"(.*-Q\d+)", iid)
    return m.group(1) if m else iid


def group(q):
    return q if q in ("MCQ", "AR") else "written"


def pairs(chapter=None, year=None):
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    pool = defaultdict(list)
    for r in K.table(V, "l1/INSTANCES.csv"):
        if r["rel"] == "origin" and r.get("vi_alt") != "y" and r["instance_id"] in cls and chapter in (None, r["chapter"]):
            pool[(r["chapter"], group(r["q_type"]))].append((r["instance_id"], S6.toks(r["stem"]), r["stem"], str(r["year"])))
    out = []
    for key, L in sorted(pool.items()):
        L.sort()
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                a, b = L[i], L[j]
                if cls[a[0]] == cls[b[0]] or question(a[0]) == question(b[0]):
                    continue
                if year and year not in (a[3], b[3]):
                    continue
                u = len(a[1] | b[1])
                o = len(a[1] & b[1]) / u if u else 0
                if o >= LIMIT:
                    out.append({"chapter": key[0], "row_a": a[0], "row_b": b[0], "overlap": f"{o:.2f}",
                                "code_a": cls[a[0]], "code_b": cls[b[0]], "sa": a[2], "sb": b[2]})
    return out


def on_file(cc):
    p = os.path.join(OUT, f"PAIRS-CH{cc}.csv")
    if not os.path.exists(p):
        return {}
    with open(p, newline="", encoding="utf-8") as f:
        return {(r["row_a"], r["row_b"]): r for r in csv.DictReader(f)}


def write(cc, found, year=None):
    old = on_file(cc)
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    rows, keys = [], set()
    for x in found:
        k = (x["row_a"], x["row_b"])
        keys.add(k)
        o = old.get(k, {})
        rows.append({**{c: x.get(c, "") for c in COLS}, "ruling": "" if o.get("ruling") == "same" else o.get("ruling", ""),
                     "reason": "" if o.get("ruling") == "same" else o.get("reason", "")})
    for k, o in old.items():                      # a pair now on one code: kept as history, ruled same
        if k not in keys and o.get("code_a") and cls.get(k[0]) != cls.get(k[1]):
            rows.append({**o, "code_a": cls.get(k[0], ""), "code_b": cls.get(k[1], "")})   # outside this --year
        elif k not in keys:
            rows.append({**o, "code_a": cls.get(k[0], ""), "code_b": cls.get(k[1], ""), "ruling": "same",
                         "reason": o["reason"] or "now one code"})
    rows.sort(key=lambda r: (r["row_a"], r["row_b"]))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"PAIRS-CH{cc}.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return sum(1 for r in rows if not r["ruling"])


def waiting(found):
    """pairs with no complete ruling on file"""
    out = []
    for x in found:
        o = on_file(x["chapter"]).get((x["row_a"], x["row_b"]))
        if not o or o["ruling"] != "different" or not o["reason"].strip() or {o["code_a"], o["code_b"]} != {x["code_a"], x["code_b"]}:
            out.append(x)
    return out


def sheet(cc, found, path):
    reg = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
    inst = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    by = defaultdict(list)
    for x in found:
        by[tuple(sorted((x["code_a"], x["code_b"])))].append(x)
    L = [f"# Close wording, different codes · chapter {cc} · {len(found)} row pairs in {len(by)} code pairs", ""]
    for (a, b), xs in sorted(by.items()):
        L.append(f"## {a} | {b} · {len(xs)} row pairs")
        for c in (a, b):
            g = reg.get(c, {})
            L.append(f"- {c} [{g.get('q_type', '')}] {g.get('name', '')} · {g.get('asks_you_to', '')} · skeleton: {g.get('skeleton', '')}")
            ids = sorted({x["row_a"] if x["code_a"] == c else x["row_b"] for x in xs})
            for i in ids:
                r = inst[i]
                L.append(f"  - {i} ({r['marks_part'] or r['q_marks_printed']}) {' '.join(r['stem'].split())}" + (f" · OPTIONS {' '.join(r['options'].split())}" if r["options"] else ""))
        L.append("")
    open(path, "w", encoding="utf-8").write("\n".join(L))
    print(f"sheet {path}: {len(found)} row pairs in {len(by)} code pairs · {os.path.getsize(path) // 1024} KB")


def apply(cc, found, path):
    with open(path, newline="", encoding="utf-8") as f:
        R = list(csv.DictReader(f))
    codes = {tuple(sorted((r["code_a"], r["code_b"]))): r for r in R if not r["row_a"].strip()}
    rows = {tuple(sorted((r["row_a"], r["row_b"]))): r for r in R if r["row_a"].strip()}
    bad = [r for r in R if r["ruling"] not in ("different", "same") or not r["reason"].strip()]
    if bad:
        sys.exit(f"REFUSED: rulings without 'different' or 'same' and a reason: {bad[:3]}")
    write(cc, found)
    p = os.path.join(OUT, f"PAIRS-CH{cc}.csv")
    wait = {(x["row_a"], x["row_b"]) for x in waiting(found)}
    with open(p, newline="", encoding="utf-8") as f:
        P = list(csv.DictReader(f))
    n = 0
    for r in P:
        k = (r["row_a"], r["row_b"])
        if k not in wait:
            continue
        x = rows.get(tuple(sorted(k))) or codes.get(tuple(sorted((r["code_a"], r["code_b"]))))
        if x:
            r["ruling"], r["reason"] = x["ruling"], x["reason"]
            n += 1
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(P)
    left = [x for x in found if (x["row_a"], x["row_b"]) in {(q["row_a"], q["row_b"]) for q in P if not q["ruling"]}]
    todo = sum(1 for r in P if r["ruling"] == "same" and r["code_a"] != r["code_b"])
    print(f"applied {n} rulings to PAIRS-CH{cc}.csv · without a ruling {len(left)} · ruled same but still on two codes {todo}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chapter")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--unruled", action="store_true")
    ap.add_argument("--year")
    ap.add_argument("--sheet")
    ap.add_argument("--apply")
    a = ap.parse_args()
    cc = a.chapter.zfill(2) if a.chapter else None
    found = pairs(cc, a.year)
    if a.sheet or a.apply:
        if not cc:
            sys.exit("--sheet and --apply need --chapter")
        return sheet(cc, waiting(found), a.sheet) if a.sheet else apply(cc, found, a.apply)
    if a.unruled:
        n = 0
        for x in waiting(found):
            n += 1
            print(f"UNRULED {x['chapter']} {x['row_a']} ({x['code_a']}) · {x['row_b']} ({x['code_b']}) · {x['overlap']}")
        print(f"pairs {len(found)} · unruled {n}")
        sys.exit(1 if n else 0)
    for x in found:
        print(f"{x['row_a']} {x['code_a']} · {x['row_b']} {x['code_b']} · {x['overlap']}\n    A: {' '.join(x['sa'].split())}\n    B: {' '.join(x['sb'].split())}")
    print(f"pairs {len(found)}")
    if a.write:
        if not cc:
            sys.exit("--write needs --chapter")
        print(f"PAIRS-CH{cc}.csv written · {write(cc, found)} waiting for a ruling")


if __name__ == "__main__":
    main()
