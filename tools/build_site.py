"""Build docs/index.html (searchable project page) from the markdown pages and data/*.json.  python3 tools/build_site.py"""
import json, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda n: open(f"{R}/{n}").read()
papers = []
def parse(fn, task):
    sec = ""
    for line in rd(fn).splitlines():
        if line.startswith("## "): sec = re.sub(r"^## \d*\.?\s*", "", line[3:]).strip(); continue
        m = re.match(r"- \*\*(.+?)\*\* — (.+?)\. \[paper\]\((\S+?)\)(?: \[code\]\((\S+?)\))?(?: — (.*))?$", line)
        if m: papers.append(dict(t=m[1], a=m[2], u=m[3], c=m[4] or "", d=m[5] or "", s=sec, k=task))
parse("production.md", "Production"); parse("papers_recent.md", "Recognition / translation")
for line in rd("papers_recent.md").splitlines():
    pass
D = json.load(open(f"{R}/data/datasets.json"))
def lb(rows, key, fn): return sorted([r for r in rows if fn(r) is not None], key=lambda r: fn(r))
cs = json.load(open(f"{R}/data/cslr.json"))["rows"]; p14 = json.load(open(f"{R}/data/slt_p14t.json"))["rows"]; isl = json.load(open(f"{R}/data/islr.json"))
L = {
 "WLASL2000 top-1 (%, higher is better)": sorted([[r["method"], f"{r['venue']} {r['year']}", r["WLASL2000"]["pi"]] for r in isl["WLASL"] if r["WLASL2000"]["pi"] is not None], key=lambda x: -x[2]),
 "PHOENIX-2014T CSLR test WER (%, lower is better)": sorted([[r["method"], f"{r['venue']} {r['year']}", r["P2014T"]["test"]] for r in cs if r["P2014T"]["test"] is not None], key=lambda x: x[2]),
 "PHOENIX-2014T SLT test BLEU-4 (%, higher is better)": sorted([[r["method"], f"{r['venue']} {r['year']}", r["test"]["b4"]] for r in p14 if r["test"] and r["test"].get("b4") is not None], key=lambda x: -x[2]),
}
data = json.dumps(dict(papers=papers, datasets=D, boards=L), ensure_ascii=False).replace("</", "<\\/")
html = open(f"{R}/tools/site_template.html").read().replace("/*DATA*/", data)
open(f"{R}/docs/index.html", "w").write(html)
print(len(papers), "papers,", len(D), "datasets")
