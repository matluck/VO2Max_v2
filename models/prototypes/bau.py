"""Prüfstand, Maße in mm. Aus dem Ordner Labor ausführen."""
import cadquery as c, math, glob
S=c.Solid
def cyl(r,h,x,y,z):return S.makeCylinder(r,h,(x,y,z))
def save(s,n,angle=0):
 print(n,len(s.Solids()),s.isValid(),round(s.Volume(),3),flush=True)
 assert s.isValid() and len(s.Solids())==1
 c.exporters.export(s,'CAD/'+n+'.step')
 a=s.rotate((0,0,0),(1,0,0),angle) if angle else s
 b=a.BoundingBox()
 a.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,-b.zmin)).exportStl('Druck/'+n+'.stl',.015,.085,relative=False)
body=c.importers.importStep(glob.glob('Quelle/Main*')[0]).val()
lid=c.importers.importStep('Quelle/Deckel-Fase.step').val()
Y=-20.75
pts=[(i*19.5,Y+j*11.25) for i in [-1,1] for j in [-1,1]]
# Sitz für Flachdichtung, 22.4 mm Prüfbohrung für Passmuster ohne Normanspruch
def rim(z,h):
 r=cyl(20,h,0,Y,z)
 for x,y in pts:
  r=r.fuse(cyl(4.5,h,x,y,z))
 return r.clean()
def holes(r,z,h,rad):
 return r.cut(*[cyl(rad,h,x,y,z) for x,y in pts]).clean()
plate=holes(rim(0,3.2),-1,6,1.5).cut(cyl(11.2,6,0,Y,-1))
groove=cyl(19.15,1.8,0,Y,-1).cut(cyl(15.85,3,0,Y,-1.5))
plate=plate.cut(groove).clean()
save(plate,'Pruefplatte',180)
seat=holes(rim(-7,7).cut(cyl(16.0,10,0,Y,-8)),-5.9,7,1.0)
save(seat,'Flanschprobe')
seal=cyl(18.9,.8,0,Y,0).cut(cyl(16.1,1.5,0,Y,-.2))
c.exporters.export(seal,'CAD/Dichtung-komprimiert.step')
dummy=S.makeCylinder(7.1,50,(33.5,-5.5,-17.5),(0,1,0))
save(dummy,'Zellattrappe',90)
# Freistellung der seitlichen Haltelippen, nur mittig
notch=S.makeCylinder(8,28,(40,19.5,-31),(0,0,1))
print('Alt Zellattrappe',dummy.intersect(body).Volume(),flush=True)
# Mittige Griffmulde und Einführöffnung. Die Haltesicherung wird separat geprüft.
new=body.cut(notch).cut(S.makeBox(8,52,14.8,(35,-6.5,-24.9)))
# Vier abgerundete Durchführungen für zwei nichtleitende Haltebänder
for y in [3,36]:
 slot=c.Workplane('XY',origin=(33.5,y,-32)).slot2D(6.6,1.8,90).extrude(28).val()
 new=new.cut(slot)
new=new.clean()
print('Mulde Abtrag',body.Volume()-new.Volume(),flush=True)
# Nur die vier Schraubdome außen ansetzen. Innere Kontur bleibt erhalten.
for x,y in pts:
 new=new.fuse(cyl(4.5,7,x,y,-7))
new=holes(new,-5.9,7,1.0)
save(new,'Grundkoerper',-90)
for name,a,b in [('Deckel',new,lid),('Platte',new,plate),('Platte-Deckel',plate,lid),('Dichtung-Platte',seal,plate),('Dichtung-Koerper',seal,new),('Zellattrappe',dummy,new),('Zellattrappe-Deckel',dummy,lid)]:
 print(name,'Ueberschneidung',a.intersect(b).Volume(),flush=True)
