# SPDX-License-Identifier: GPL-3.0-or-later
"""Basic mesh topology and bounds checks for exported ASCII STL mockups."""
from collections import Counter, defaultdict, deque
from pathlib import Path
import math
import sys

EXPECTED={"tray":(133,78,3),"base":(165,110,48),"lid":(165,110,3)}

def inspect(path):
    vertices=[]
    for line in path.read_text().splitlines():
        p=line.split()
        if p and p[0]=="vertex":
            if len(p)!=4: raise ValueError("Malformed vertex")
            v=tuple(float(x) for x in p[1:])
            if not all(math.isfinite(x) for x in v): raise ValueError("Non-finite vertex")
            vertices.append(v)
    if not vertices or len(vertices)%3: raise ValueError("Missing or incomplete triangles")
    edges=Counter();faces=defaultdict(list);signed=0
    for i in range(0,len(vertices),3):
        a,b,c=vertices[i:i+3]
        if len({a,b,c})!=3: raise ValueError("Degenerate triangle")
        ab=tuple(y-x for x,y in zip(a,b)); ac=tuple(y-x for x,y in zip(a,c))
        cross=(ab[1]*ac[2]-ab[2]*ac[1],ab[2]*ac[0]-ab[0]*ac[2],ab[0]*ac[1]-ab[1]*ac[0])
        if sum(x*x for x in cross)<1e-14: raise ValueError("Zero-area triangle")
        signed+=sum(x*y for x,y in zip(a,cross))/6
        for edge in ((a,b),(b,c),(c,a)):
            e=tuple(sorted(edge));edges[e]+=1;faces[e].append(i//3)
    if any(n!=2 for n in edges.values()): raise ValueError("Nonmanifold/open edge")
    adj=defaultdict(set)
    for f,g in faces.values():
        adj[f].add(g);adj[g].add(f)
    seen={0};queue=deque([0])
    while queue:
        for index in adj[queue.popleft()]-seen:
            seen.add(index);queue.append(index)
    if len(seen)!=len(vertices)//3: raise ValueError("Disconnected triangle shells")
    bounds=tuple(max(v[i] for v in vertices)-min(v[i] for v in vertices) for i in range(3))
    if signed<=0: raise ValueError("Nonpositive signed volume")
    return bounds,len(vertices)//3,signed

def main():
    root=Path(__file__).parent / "stl"
    for name,target in EXPECTED.items():
        b,n,v=inspect(root/(name+".stl"))
        if any(abs(x-y)>0.01 for x,y in zip(b,target)): raise ValueError("Unexpected bounds")
        print(f"{name}: {n} triangles, bounds {b} mm, volume {v:.1f} mm3, closed connected mesh")
if __name__=="__main__":
    try: main()
    except (ValueError,OSError) as exc:
        print(exc,file=sys.stderr);sys.exit(1)
