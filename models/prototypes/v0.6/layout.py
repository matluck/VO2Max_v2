"""VO2Max_v2 V0.6 · NEW · GPL-3.0 · CadQuery 2.7.0
Layout study only. No person, mask test, live cell or fabrication.
Millimetres. Run in this directory. See README for all assumptions.
"""
import base64, gzip, json, itertools, math
from pathlib import Path
import cadquery as cq
import numpy as np
S=cq.Solid
def box(x,y,z,w,d,h):
    return S.makeBox(w,d,h,(x,y,z))
def ax(x,l,r,y=0,z=86):
    return S.makeCylinder(r,l,(x,y,z),(1,0,0))
def up(x,y,z,h,r):
    return S.makeCylinder(r,h,(x,y,z))
def front(x,y,z,l,r):
    return S.makeCylinder(r,l,(x,y,z),(0,1,0))
def shell(x,l,r,b):
    return ax(x,l,r).cut(ax(x-1,l+2,b))
def roundbox(x,y,z,w,d,h,r=3):
    return cq.Workplane("XY").box(w,d,h,centered=False).edges("|Z").fillet(r).val().translate((x,y,z))
def bbox(s):
    b=s.BoundingBox()
    return [round(v,3) for v in [b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax]]
parts=[]
def add(name,color,shape):
    assert shape.isValid() and shape.Volume()>0,name
    parts.append((name,color,shape))
def comp(items):
    return cq.Compound.makeCompound(items)
def loft(profiles):
    return S.makeLoft([cq.Workplane('YZ',origin=(x,0,86+dz)).ellipse(y,z).val() for x,y,z,dz in profiles],True)

# Mask outline is a stylised placeholder only. No anatomical fit inferred.
lip=loft([(-122,40,53,6),(-118,46,61,6),(-109,46,61,6),(-104,42,56,6)]).cut(
    loft([(-123,36,49,6),(-103,36,49,6)]))
add('Cushion','#46b4ac',lip)
mask=loft([(-104,42,56,6),(-93,42,53,7),(-73,35,39,7),(-55,18,18,0)]).cut(
    loft([(-105,39,53,6),(-93,39,50,7),(-73,32,36,7),(-54,15,15,0)]))
add('Mask','#b3deda',mask)
add('Socket22F','#358481',shell(-55,22,17,11.3).fuse(shell(-49,4,21,17)).clean())
# Cylindrical interface symbol, deliberately not an ISO gauge.
add('Plug22M','#f0b050',shell(-51,18,11,9).fuse(shell(-33,13,16,9)).clean())
valve=ax(-20,40,21).fuse(up(0,0,86,37,11)).cut(ax(-21,42,12),up(0,0,86,38,8))
add('ValveSpace','#bd7650',valve)
# Original firmware diameters as ideal circles, taper lengths guessed.
def cone(x,l,a,b):
    return S.makeCone(a,b,l,(x,0,86),(1,0,0))
bore=ax(19,24,13).fuse(cone(43,15,13,9.5),ax(58,18,9.5),cone(76,38,9.5,13),ax(114,15,13))
head=ax(20,108,18).cut(bore)
for x in [34,67]:
    head=head.fuse(front(x,-28,86,13,3.8)).cut(front(x,-29,86,29,1.3))
add('FlowHead','#138982',head.clean())
add('Bridge','#71899b',shell(128,35,16,13))
# 1 l nominal cylinder. Annular end walls excluded.
mix=shell(166,160,47,45).fuse(shell(163,3,47,13))
mix=mix.fuse(front(221,-56,86,12,4)).cut(front(221,-57,86,18,1.5))
add('MixSpace','#7da9ba',mix.clean())
add('Outlet','#376a80',shell(326,5,47,13).fuse(shell(331,22,16,13)).clean())
# Layout tray, separated power and oxygen zones. Clearances have no tolerance stack.
tray=roundbox(12,-198,0,246,118,46,7).cut(roundbox(15,-195,3,240,112,45,5))
tray=tray.fuse(box(182,-195,3,3,112,43),box(98,-195,3,3,58,43),box(101,-140,3,81,3,43))
for x,z in [(46,22),(56,22),(221,34)]:
    tray=tray.cut(front(x,-85,z,7,4.4).fuse(box(x-4.4,-85,z,8.8,7,30)))
for x,y in [(20,-90),(20,-188),(173,-90),(173,-188),(194,-90),(194,-188),(249,-90),(249,-188)]:
    tray=tray.fuse(up(x,y,3,43,4)).cut(up(x,y,36,12,1.6))
add('Tray','#344e65',tray.clean())
def cover(x,w,xs):
    return roundbox(x,-198,46,w,118,3).cut(*(up(k,y,45,5,1.9) for k in xs for y in [-90,-188]))
add('MainLid','#59768d',cover(12,171,[20,173]))
add('GasLid','#7c9cae',cover(184,74,[194,249]))
# L shaped carrier
pcb=box(26,-132,8,138,43,1.6).fuse(box(26,-182,8,67,50,1.6)).clean()
add('Carrier','#236e55',pcb)
def board(x,y,w,d):
    return roundbox(x,y,12,w,d,1.6,1)
esp=board(32,-175,54,28).fuse(box(32,-166,13.6,7,10,3.5))
add('ESP32','#176079',esp)
add('Radio','#b4c6cf',box(46,-170,13.6,21,18,3))
add('Headers','#e8b44d',comp([box(34+3*i,y,13.6,1.5,1.5,2) for i in range(16) for y in (-174,-149)]))
add('SDP811','#334a56',box(35,-118,12,32,22,16).fuse(
    front(46,-96,22,16,3),front(56,-96,22,16,3)))
add('BMP390','#318a9b',board(82,-121,23,23))
add('SHT4x','#5079a8',board(123,-121,23,23))
add('Chips','#283c50',comp([box(x,-114,13.6,7,7,3) for x in [90,131]]))
add('Sockets','#e9e3cf',comp([box(x,-130,9.6,12,6,6) for x in [40,82,123]]))
add('BatteryDummy','#e3963c',roundbox(107,-185,3,60,37,25,5))
add('PackLabel','#ffdf9b',roundbox(119,-179,28,36,25,.5))
# Exact envelope only. Internal details schematic.
add('SEN0322','#297652',roundbox(202,-151,7,37,27,1.6,1))
add('Cell','#cedae1',up(218,-137.5,8.6,22.9,11.6))
add('O2Socket','#e5be68',box(232,-144,8.6,7,13,8))
add('GasHood','#73b1b5',box(199,-154,32,43,33,7).fuse(front(221,-121,34,41,3)).clean())
# Two saddles with nominal contact, no rated load or restraint.
feet=[roundbox(172,-54,0,148,108,5,6)]
for x in [178,294]:
    feet.append(box(x,-49,5,18,98,63).cut(ax(x-1,20,47)))
add('BenchCradle','#546978',feet[0].fuse(*feet[1:]).clean())
# Check across all rigid solids using exact BRep intersections.
groups=[0,0,0,1,2,3,4,5,6,7,8,9,10,11,11,11,12,13,13,13,10,14,14,15,15,15,16,17]
assert len(groups)==len(parts)
checks=[]
for (n,_,a),(m,_,b) in itertools.combinations(parts,2):
    A,B=bbox(a),bbox(b)
    if all(min(A[i+1],B[i+1])-max(A[i],B[i])>0 for i in (0,2,4)):
        v=a.intersect(b).Volume()
        if v>1e-5: checks.append((n,m,v))
print('Overlap mm3',checks,flush=True)
assert not checks
# Continuous vertical lift: conservative swept boxes for each CAD solid.
# First remove lids, then hood, sensors, battery, then carrier. Tray remains.
# Test against tray and all still installed lower components.
present=set(range(7,17))
for g in (8,9,16,15,12,11,13,14,10):
    present.remove(g)
    for i,(name,_,s) in enumerate(parts):
        if groups[i]!=g: continue
        chunks=s.Solids()
        if name=='SDP811':
            chunks=[box(35,-118,12,32,22,16),front(46,-96,22,16,3),front(56,-96,22,16,3)]
        if name=='GasHood':
            chunks=[box(199,-154,32,43,33,7),front(221,-121,34,41,3)]
        if name=='Carrier':
            chunks=[box(26,-132,8,138,43,1.6),box(26,-182,8,67,50,1.6)]
        for chunk in chunks:
            x,X,y,Y,z,Z=bbox(chunk)
            sweep=box(x,y,z,X-x,Y-y,250)
            for k,(other,_,ob) in enumerate(parts):
                if groups[k] not in present: continue
                overlap=sweep.intersect(ob).Volume()
                assert overlap<1e-5,(name,other,overlap)
    print('Lift OK',g,flush=True)
assembly=cq.Assembly(name='OpenVO2_LAYOUT_ONLY')
for name,color,s in parts:
    assembly.add(s,name=name,color=cq.Color(color))
assembly.export('Layout.step')
def mesh(s):
    v,t=s.tessellate(.12,.22)
    v=np.round(np.array([p.toTuple() for p in v])*100).astype('<i4')
    t=np.array(t,dtype='<u2')
    assert len(v)<65535
    return [len(v),len(t),base64.b64encode(v.tobytes()+t.tobytes()).decode()]
data=[]
clip=box(-180,0,-10,600,200,300)
for i,(name,col,s) in enumerate(parts):
    # Cut at y=0 for head and mixing system.
    section=s.intersect(clip) if groups[i]<=6 else None
    data.append([groups[i],col,bbox(s),mesh(s),mesh(section) if section else None])
def gz(b):return gzip.compress(b,mtime=0)
Path('Layout.step.gz').write_bytes(gz(Path('Layout.step').read_bytes()))
Path('mesh.b64').write_bytes(base64.b64encode(gz(json.dumps(data,separators=(',',':')).encode())))
print('BRep pairs',len(parts)*(len(parts)-1)//2, 'bodies',len(parts))
print('Nominal chamber mL',math.pi*45**2*160/1000)
