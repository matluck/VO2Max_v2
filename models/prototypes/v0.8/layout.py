"""NEW · matluck / VO2Max_v2 · V0.8 · GPL-3.0
Inert comparison envelopes. No air path, no live battery or human use.
Derived from the fork's V0.6 layout. Run from this directory.
"""
from pathlib import Path
import math, json, gzip, base64, itertools, csv
import cadquery as c
import numpy as np
S=c.Solid
def box(x,y,z,l,w,h):
    return S.makeBox(l,w,h,(x,y,z))
def rect(x,y,z,l,w,h,r=0):
    a=box(x,y-w/2,z-h/2,l,w,h)
    return c.Workplane(obj=a).edges('|X').fillet(r).val() if r else a
def cyl(x,l,r,y=0,z=0):
    return S.makeCylinder(r,l,(x,y,z),(1,0,0))
def ring(x,l,r,b):
    return cyl(x,l,r).cut(cyl(x-1,l+2,b))
def loft(rows):
    return S.makeLoft([c.Workplane('YZ',origin=(x,0,dz)).ellipse(y,z).val() for x,y,z,dz in rows],True)
def bounds(s):
    from OCP.BRepBndLib import BRepBndLib
    from OCP.Bnd import Bnd_Box
    b=Bnd_Box();BRepBndLib.AddOptimal_s(s.wrapped,b,False,False)
    return np.round(np.array(b.Get())[[0,3,1,4,2,5]],3).tolist()

def mesh(s):
    v,t=s.tessellate(.1,.24)
    v=np.round(np.array([p.toTuple() for p in v])*100).astype('<i4')
    assert len(v)<65535
    return [len(v),len(t),base64.b64encode(v.tobytes()+np.array(t,dtype='<u2').tobytes()).decode()]
def combine(shapes):
    return c.Compound.makeCompound(shapes)
def rot(s,n):
    return s.rotate((0,0,0),(1,0,0),n) if n else s
def add(g,n,color,s):
    assert s.isValid() and s.Volume()>0,n
    parts.append((g,n,color,s))
parts=[]
add(0,'Cushion','#319d97',loft([(-89,40,53,6),(-85,46,61,6),(-76,46,61,6),(-71,42,56,6)]).cut(loft([(-90,36,49,6),(-70,36,49,6)])))
add(0,'Mask','#b3deda',loft([(-71,42,56,6),(-60,42,53,7),(-40,35,39,7),(-22,18,18,0)]).cut(loft([(-72,39,53,6),(-60,39,50,7),(-40,32,36,7),(-21,15,15,0)])))
add(0,'Socket','#398887',ring(-22,22,17,11.3))
# Four symbolic strap slots. The bridge conveys the load path only.
arms=[]
for sign in [-1,1]:
    cheek=rect(-69,sign*46,0,17,4,54).fuse(rect(-66,sign*42,0,9,4,10)).cut(parts[1][3])
    for z in [-19,19]:
        cheek=cheek.cut(rect(-64,sign*46,z,6,6,13))
    arms.extend([cheek,rect(-52,sign*46,0,32,3,9)])
add(1,'SideArms','#566f86',combine(arms))
# Simulated attachment points, no straps/load rating.
add(2,'Crossbar','#647f91',rect(-20,0,0,2,96,12,4).cut(cyl(-21,4,17.4)))
add(3,'DummyPlug','#f5b64a',cyl(-17,17,10.8).fuse(cyl(0,3,17)))
# Blind core. No geometry for use as respiratory equipment.
add(4,'Core','#158b81',ring(3,37,17,13).fuse(ring(40,3,18,13)))
add(4,'Stop','#e49b4e',cyl(4,1,13))
# Plain solid volume token. No sampling path, no open channel.
add(4,'SampleBlank','#e1b54d',cyl(5,8,9))
common=parts[:]
# mass budgets in g, groups. Plastic mass computed from exact solid volumes.
weights={0:75,3:5,4:15,6:19,7:6,8:8,9:25}
rows=[];views=[]
def overlap(a,b):
    A,B=bounds(a),bounds(b)
    if any(min(A[i+1],B[i+1])<=max(A[i],B[i]) for i in [0,2,4]):return 0
    return a.intersect(b).Volume()
def layout(key):
    global parts
    parts=common[:]

    # Separate pods behind the socket plane. X is the withdrawal axis.
    centers=[(35,16.5),(35,-19),(-35,24),(-35,-12)]
    def place(g,n,col,s):
        y,z=centers[g-6]
        add(g,n,col,s.translate((0,y,z)))
    place(6,'O2PCB','#206b52',rect(-14,0,0,1.6,27,37,2))
    place(6,'O2Cell','#c8d8df',cyl(-12.4,22.9,11.6,0,-4))
    place(6,'O2Socket','#e0a647',rect(-12.4,0,14,7,13,6))
    place(7,'SDP811','#386579',rect(-14,0,0,16,18,29,1))
    for k in (-6,6):
        place(7,'Port'+str(k),'#83bfb9',cyl(2,11.05,3,0,k))
    place(8,'XIAO','#238679',rect(-14,0,0,1.6,17.8,21,1))
    place(8,'Radio','#bdcbd3',rect(-12.4,0,3,3,13,11))
    place(8,'USB','#d7dde2',rect(-12.4,0,-7,4,9,6))
    place(9,'PackBlank','#f19840',rect(-14,0,0,16,24,46,4))
    place(9,'Label','#ffdf9c',rect(2,0,0,.4,14,30,2))
    # End bosses with aligned clearance holes. Rear support pads only.
    for sign,face,g in [(1,22,10),(-1,7,11)]:
        cy=35*sign
        pod=rect(-18,cy,0,face+18,33,83,6).cut(rect(-16.7,cy,0,face+18,30.4,80.4,4.7))
        lid=rect(face,cy,0,1.35,33,83,6)
        for z in (-38,38):
            pod=pod.fuse(cyl(-16.7,face+16.7,2.7,cy,z)).cut(cyl(face-6,7,1,cy,z))
            lid=lid.cut(cyl(face-1,4,1.3,cy,z))
        for j in ([6,7] if sign>0 else [8,9]):
            _,zc=centers[j-6]
            for dz in (-6,6):
                pod=pod.fuse(rect(-16.7,cy,zc+dz,2.7,13,2))
        add(5,'Pod'+str(g),'#234c61',pod.clean())
        add(g,'Lid'+str(g),'#538ba1' if g==10 else '#3f7081',lid)
    # Nominal outer envelopes and reserved linear connector space.
    spec={6:(24.5,27,37),7:(27.05,18,29),8:(5.6,17.8,21),9:(16.4,24,46)}
    # Verify collision pairs and continuous swept module envelopes after lid removal.
    for (_,a,_,u),(_,b,_,v) in itertools.combinations(parts,2):
        hit=overlap(u,v)
        assert hit<1e-5,(key,a,b,hit)
    grouped=[combine([s for i,_,_,s in parts if g==i]) for g in range(12)]
    lids=[]
    for g in (6,7,8,9):
        x,X,y,Y,z,Z=bounds(grouped[g])
        path=box(x,y,z,100,Y-y,Z-z)
        for k in range(10):
            if k!=g:assert overlap(path,grouped[k])<1e-5,(g,k)
        lids.append([k for k in (10,11) if overlap(path,grouped[k])>1e-5])

        assert np.allclose([X-x,Y-y,Z-z],spec[g]),g
        print('slot',g,'XYZ',spec[g],'front gap',round((22 if g<8 else 7)-X,2))
    for g,face,sign in [(10,22,1),(11,7,-1)]:
        assert bounds(grouped[g])[0]==face
        for other in range(12):
            if g==other:continue
            x,X,y,Y,z,Z=bounds(grouped[g])
            assert overlap(box(face,y,z,100,Y-y,Z-z),grouped[other])<1e-5
        for z in (-38,38):
            probe=cyl(face-5,10,.99,35*sign,z)
            assert all(overlap(probe,v)<1e-5 for v in grouped)
    assert lids==[[10],[10],[11],[11]]
    def balance(density):
        masses=[weights[g] if g in weights else s.Volume()*density/1000 for g,s in enumerate(grouped)]
        xyz=np.array([list(s.Center().toTuple()) for s in grouped])
        # Connector/electronics overhead represented as a separate point mass
        center=(np.array(masses)@xyz+np.array([12,0,0])*10)/(sum(masses)+10)
        return sum(masses)+10,center,masses
    mass,center,mg=balance(1.1)
    x,X,y,Y,z,Z=bounds(combine(grouped[5:]+[grouped[4]]))
    # Forward projection above the socket plane and proxy sightline.
    angleproxy=math.degrees(math.atan2(75-Z,94+23.35))
    stats=[key,Y-y,Z-z,X,round(mass-75,1),round(mass,1),*np.round(center,2),
           round((center[0]+89)*mass*9.81e-6,3),round(angleproxy,1),
           round(balance(.95)[0],1),round(balance(1.25)[0],1),len(lids[-1])]
    print([float(v) if not isinstance(v,str) else v for v in stats],'panels',lids,'pairs',len(parts)*(len(parts)-1)//2,flush=True)
    rows.append(stats)
    assembly=c.Assembly(name='Compact_'+key+'_INERT')
    data=[]
    for g,n,col,s in parts:
        assembly.add(s,name=n,color=c.Color(col))
        data.append([g,col,bounds(s),mesh(s),None])
    assembly.export(key+'.step')
    views.append(dict(data=data,stats=stats,mg=np.round(mg,1).tolist(),lids=lids))

layout('A8')
src=Path('../v0.7/OpenVO2-Compact.html').read_text(encoding='utf8')
payload=src.split("atob('")[1].split("'")[0]
old=json.loads(gzip.decompress(base64.b64decode(payload)))[0]
old['stats'][0]='A7'
views.append(old)
rows.append(old['stats'])
with open('comparison.csv','w',encoding='utf8',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('variant width_mm height_mm projection_mm module_g total_g CGx_mm CGy_mm CGz_mm moment_Nm sight_proxy_deg total_low_density_g total_high_density_g pack_panels'.split())
    w.writerows(rows)
Path('models.gz').write_bytes(gzip.compress(json.dumps(views,separators=(',',':')).encode(),mtime=0))
import zipfile
with zipfile.ZipFile('A8-STEP.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.write('A8.step')
