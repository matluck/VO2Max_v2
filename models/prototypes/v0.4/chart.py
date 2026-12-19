"""Generate a static GitHub preview from windows.csv, using only Python."""
import csv
from pathlib import Path
root=Path(__file__).parent
with (root/'windows.csv').open() as f:
    rows=[list(map(float,row)) for row in list(csv.reader(f))[1:]]
parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 450" font-family="sans-serif" font-size="15" fill="#143654">',
       '<rect width="880" height="450" rx="14" fill="#f6fafc"/>',
       '<text x="34" y="36" font-weight="bold" font-size="21">Synthetische Rampe · gleitende 30-Sekunden-Mittel</text>',
       '<text x="34" y="64">O₂-Modell in l/min · T400 · T90 15 s · 0,15 Vol.-% · keine Messdaten</text>']
def x(t): return 65+(t-30)*652/570
def y(v): return 362-54*(v-1)
for n in range(1,7):
    parts.append(f'<path d="M65 {y(n)}H717" stroke="#d7e3ec"/><text x="42" y="{y(n)+5}">{n}</text>')
for t in [30,120,240,360,480,600]:
    parts.append(f'<text x="{x(t)}" y="386" text-anchor="middle">{t}</text>')
parts.append('<text x="751" y="386">Zeit (s)</text>')
for j,col,label,px,py in [(2,'#b74415','1 l kontinuierlich',38,128),(1,'#163854','Referenz',323,169),(4,'#00755e','Ideale Chargen',523,201)]:
    pts=' '.join(f'{x(a[0]):.1f},{y(a[j]):.2f}' for a in rows)
    dash='stroke-dasharray="6 4"' if j==4 else ''
    parts.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2.6" {dash} fill="none"/>')
    parts.append(f'<text x="{px}" y="426" fill="{col}" font-weight="bold">{label}</text>')
    parts.append(f'<text x="737" y="{py}" fill="{col}">max {max(a[j] for a in rows):.3f}</text>')
(root/'ramp.svg').write_text('\n'.join(parts+['</svg>']),encoding='utf8')
