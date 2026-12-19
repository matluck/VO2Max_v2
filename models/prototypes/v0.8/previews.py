from PIL import Image,ImageDraw,ImageFont
import os,subprocess
os.environ['HOME']=os.getcwd()
a=Image.new('RGB',(840,1000),'#ffffff')
draw=ImageDraw.Draw(a)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
for j in range(2):
 x=j*420
 draw.text((x+15,13),['A8    Zurückgesetzt','A7    Ausgangsmodell'][j],font=font,fill='#15394b')
 draw.text((x+15,44),['103 × 83 × 43 mm    ·    ca. 212 g','102 × 86 × 55 mm    ·    ca. 218 g'][j],font=small,fill='#3a6974')
 for i in range(5):
    k=f'p{j}{i}'
    im=Image.frombytes("RGBA",(1334,862),open(k+'.rgba','rb').read()).resize((860,556))
    p=Image.new('RGBA',im.size,'#edf4f8');p.alpha_composite(im)
    subprocess.run(['inkscape',k+'.svg','-o',k+'.png'],stderr=subprocess.DEVNULL)
    p.alpha_composite(Image.open(k+'.png').convert('RGBA'))
    p.convert('RGB').save(k+'.jpg',quality=92)
    if i<3:a.paste(p.resize((416,269)),(x+2,76+i*276))
draw.text((18,917),'OpenVO₂   /   V0.8     •     Gesperrter Luftweg · niemals aufsetzen',font=font,fill='#143b44')
draw.text((18,954),'B × H × Überstand ab Anschluss. Geschätzte Masse inkl. Maske. S = Schwerpunkt.',font=small,fill='#385668')
a.save('V08.jpg',quality=94)
