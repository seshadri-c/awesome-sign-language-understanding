"""Generate the README tables from data/*.json and data/datasets.json.  Run: python3 tools/build.py"""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(f"{R}/data/{n}.json"))
def w(p, s):
    os.makedirs(os.path.dirname(f"{R}/{p}"), exist_ok=True); open(f"{R}/{p}", "w").write(s)
def ax(a): return f"[arXiv](https://arxiv.org/abs/{a})" if a else ""
def f(x, nd=1):
    if x is None: return "–"
    return f"{x:.{nd}f}"
def name(r):
    n = r.get("method") or r.get("system"); return n
def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"] + ["| " + " | ".join(map(str, r)) + " |" for r in rows]) + "\n"
FOOT = "\nNumbers are as reported by the cited papers (or by a later paper that re-implemented the method, where noted); protocols differ between rows, so read the *Input* and *Extra data* columns before comparing.\n"

# ---------------- datasets
D = J("datasets")
def dlink(d):
    return f"[{d['name']}]({d['url']})" if d.get("url") else d["name"]
rows = []
for d in sorted(D, key=lambda x: (x["year"], x["name"])):
    rows.append([dlink(d), d["year"], d["lang"], d["region"], d["task"], d["size"], d["vocab"], d["signers"] if d["signers"] else "n.r.", d["split"], d["hours"] if d["hours"] else "–", d["modal"]])
w("datasets.md", "# Datasets\n\n" + f"{len(D)} sign language datasets, ordered by publication year. Split: SI = signer-independent, SD = signer-dependent or random, NS = not specified. n.r. = not reported.\n\n" +
  table(["Dataset", "Year", "Language", "Region", "Task", "Size", "Vocabulary", "Signers", "Split", "Hours", "Modalities"], rows))

# ---------------- benchmarks
isl = J("islr"); parts = ["# Isolated sign language recognition (ISLR)\n\nTop-1 per-instance (P-I) and per-class (P-C) accuracy in %. – = not reported.\n"]
for ds, subs in (("WLASL", ["WLASL100", "WLASL300", "WLASL1000", "WLASL2000"]), ("MSASL", ["MSASL100", "MSASL200", "MSASL500", "MSASL1000"])):
    parts.append(f"\n## {'MS-ASL' if ds=='MSASL' else 'WLASL'}\n\n")
    rows = []
    for r in sorted(isl[ds], key=lambda r: (r["year"], r["method"])):
        cells = []
        for s in subs:
            v = r.get(s) or {}; cells += [f(v.get("pi")), f(v.get("pc"))]
        rows.append([r["method"], f"{r['venue']} {r['year']}", r["modality"], ax(r["arxiv"])] + cells)
    head = ["Method", "Venue", "Input", "Paper"] + [f"{s.replace('WLASL','').replace('MSASL','')} {k}" for s in subs for k in ("P-I", "P-C")]
    parts.append(table(head, rows))
parts.append(FOOT); w("benchmarks/islr.md", "".join(parts))

cs = J("cslr")["rows"]
rows = []
for r in sorted(cs, key=lambda r: (r["year"], r["method"])):
    rows.append([r["method"], f"{r['venue']} {r['year']}", r["input"], ax(r["arxiv"]), f(r["P2014"]["dev"]), f(r["P2014"]["test"]), f(r["P2014T"]["dev"]), f(r["P2014T"]["test"]), f(r["CSLDaily"]["dev"]), f(r["CSLDaily"]["test"])])
w("benchmarks/cslr.md", "# Continuous sign language recognition (CSLR)\n\nWord error rate (WER, %, lower is better) on dev/test.\n\n" +
  table(["Method", "Venue", "Input", "Paper", "P14 dev", "P14 test", "P14T dev", "P14T test", "CSL-Daily dev", "CSL-Daily test"], rows) + FOOT)

def bl(v): return (v or {}).get("b4")
def ro(v): return (v or {}).get("rouge")
p14 = J("slt_p14t")["rows"]; co = J("slt_csl_open")
rows = [[r["method"], f"{r['venue']} {r['year']}", r["input"], r["gloss"], ax(r["arxiv"]), f(ro(r["dev"])), f(bl(r["dev"])), f(ro(r["test"])), f(bl(r["test"]))] for r in sorted(p14, key=lambda r: (r["year"], r["method"]))]
s = "# Sign language translation (SLT)\n\nROUGE-L and BLEU-4 (%, higher is better). *Gloss* says whether gloss annotations are used.\n\n## PHOENIX-2014T\n\n"
s += table(["Method", "Venue", "Input", "Gloss", "Paper", "Dev R", "Dev B4", "Test R", "Test B4"], rows)
rows = [[r["method"], f"{r['venue']} {r['year']}", r["input"], r["gloss"], ax(r["arxiv"]), f(ro(r["dev"])), f(bl(r["dev"])), f(ro(r["test"])), f(bl(r["test"]))] for r in sorted(co["CSLDaily"], key=lambda r: (r["year"], r["method"]))]
s += "\n## CSL-Daily\n\n" + table(["Method", "Venue", "Input", "Gloss", "Paper", "Dev R", "Dev B4", "Test R", "Test B4"], rows)
rows = [[r["method"], f"{r['venue']} {r['year']}", r["input"], r["gloss"], ax(r["arxiv"]), f(bl(r["How2Sign"])), f(bl(r["OpenASL"]))] for r in sorted(co["OpenDomain"], key=lambda r: (r["year"], r["method"]))]
s += "\n## Open-domain: How2Sign and OpenASL\n\n" + table(["Method", "Venue", "Input", "Gloss", "Paper", "How2Sign B4", "OpenASL B4"], rows)
w("benchmarks/slt.md", s + FOOT)

ll = J("llm_systems")["rows"]
rows = []
for r in sorted(ll, key=lambda r: (r["year"], r["system"])):
    b = r["bleu4"]; rows.append([r["system"], f"{r['venue']} {r['year']}", ax(r["arxiv"]), r["lm"], r["lm_size"], ", ".join(f"{k}: {f(v)}" for k, v in b.items())])
w("benchmarks/llm_slt.md", "# Language-model-based SLT systems\n\nSystems that connect a visual encoder to a pretrained language model. BLEU-4 per dataset.\n\n" + table(["System", "Venue", "Paper", "Language model", "Size", "BLEU-4"], rows))

# ---------------- paper list (every method that appears in a benchmark, by year)
seen = {}
def add(task, r):
    k = r["arxiv"] or name(r)
    e = seen.setdefault(k, dict(name=name(r), venue=r["venue"], year=r["year"], arxiv=r["arxiv"], tasks=set()))
    e["tasks"].add(task)
for ds in isl:
    for r in isl[ds]: add("ISLR", r)
for r in cs: add("CSLR", r)
for r in p14: add("SLT", r)
for ds in co:
    for r in co[ds]: add("SLT", r)
for r in ll: add("LM-based SLT", r)
by = {}
for e in seen.values(): by.setdefault(e["year"], []).append(e)
s = "# Papers by year\n\nEvery method that appears in the benchmark tables, grouped by year.\n"
for y in sorted(by, reverse=True):
    s += f"\n## {y}\n\n"
    for e in sorted(by[y], key=lambda e: e["name"].lower()):
        s += f"- **{e['name']}**, {e['venue']} ({', '.join(sorted(e['tasks']))}) {ax(e['arxiv'])}\n"
w("papers.md", s)
print({"datasets": len(D), "papers": len(seen)})
