import cadquery as c
g=c.importers.importStep('CAD/Grundkoerper.step').val()
# Konservative Hülle des gesamten geraden Auszugs inkl. Zellattrappe
test=c.Solid.makeBox(34,50,14.2,(26.4,-5.5,-24.6))
print('Auszug, Schnittvolumen mm3',test.intersect(g).Volume())
# 4 exemplarische Kernlochachsen, durchgehender Schraubenweg bis zur Platte
for x in [-19.5,19.5]:
 for y in [-32,-9.5]:
  a=c.Solid.makeCylinder(.98,9.5,(x,y,-5.7))
  print('Kern',x,y,'Schnittvolumen mm3',a.intersect(g).Volume())
