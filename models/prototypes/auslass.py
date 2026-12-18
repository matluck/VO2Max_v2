from cadquery import *
import cadquery as c
# Prüfstand mit separater Halterung. Koordinaten wie Original. 
def stadium(y,w,h):
 r=h/2;a=(w-h)/2
 return (c.Workplane('XZ',origin=(0,y,-20)).moveTo(-a,r).lineTo(a,r).threePointArc((a+r,0),(a,-r)).lineTo(-a,-r).threePointArc((-a-r,0),(-a,r)).close().val())
def funnel(t):
 return c.Solid.makeLoft([stadium(57,37+2*t,8+2*t),stadium(93,43+2*t,12+2*t)],ruled=True)
s=funnel(1.8).cut(funnel(0))
print(s.Volume(),s.isValid(),len(s.Solids()))
assert s.isValid() and len(s.Solids())==1
c.exporters.export(s,'CAD/Diffusor-Versuch.step')
s.rotate((0,0,0),(1,0,0),-90).translate((0,20,93)).exportStl('Druck/Diffusor-Versuch.stl',.015,.085,relative=False)
for f in ['Quelle/Deckel-Fase.step','CAD/Grundkoerper.step']:
 a=c.importers.importStep(f).val();print(f,'Schnittvolumen',s.intersect(a).Volume(),'Abstand',s.distance(a))
