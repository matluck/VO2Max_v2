import cadquery as c,glob
def load(n):return c.importers.importStep('CAD/'+n+'.step').val()
g=load('Grundkoerper');d=load('Zellattrappe')
# Only side of tray
s=g.intersect(c.Solid.makeBox(20,54,24,(25,-7.5,-30)))
for x in [0,1,2,3,4,5,6,8,10,12]:
 print('Versatz +X',x,'mm, Schnitt in mm3',d.translate((x,0,0)).intersect(s).Volume(),flush=True)
for f in glob.glob('CAD/*.step'):
 a=c.importers.importStep(f).val();print(f,a.isValid(),len(a.Solids()))
 assert a.isValid() and len(a.Solids())==1
 a.exportStl('CAD/'+f[4:-5]+'.stl',.03,.12,relative=False)
