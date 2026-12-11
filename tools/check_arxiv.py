"""Check every arXiv link in staging/*.md: the page must exist and its title must match the listed title."""
import re, glob, sys, time, subprocess, html, difflib, json
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', html.unescape(s).lower().replace('\n', ' ')).split()
out = {}
for f in sorted(glob.glob('staging/*.md')):
    for line in open(f):
        m = re.match(r'- \*\*(.+?)\*\*', line)
        for i in re.findall(r'arxiv\.org/abs/([0-9]{4}\.[0-9]{4,5})', line):
            if m: out.setdefault(i, (m.group(1), f))
res = {}
for n, (i, (t, f)) in enumerate(out.items()):
    h = subprocess.run(['curl', '-sL', '--max-time', '25', f'https://arxiv.org/abs/{i}'], capture_output=True, text=True).stdout
    m = re.search(r'<title>\s*\[[^\]]+\]\s*(.*?)\s*</title>', h, re.S)
    got = m.group(1) if m else None
    r = difflib.SequenceMatcher(None, norm(t), norm(got or '')).ratio() if got else 0
    res[i] = dict(listed=t, arxiv=got, ratio=round(r, 2), file=f)
    time.sleep(1.2)
json.dump(res, open('/private/tmp/claude-501/s/151995961639/scratchpad/arxiv_check.json', 'w'), indent=1)
bad = {k: v for k, v in res.items() if v['ratio'] < 0.85}
print(len(res), 'checked,', len(bad), 'mismatch/missing')
for k, v in bad.items(): print(k, v['ratio'], '|', v['listed'][:70], '|', (v['arxiv'] or 'NONE')[:70])
