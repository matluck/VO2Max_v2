<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline';style-src 'unsafe-inline';connect-src 'none'">
<title>OpenVO₂ · Compact 0.8</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#163a44;background:#eff4f5;font:14px/1.45 system-ui,sans-serif;display:flex;flex-direction:column;height:100dvh}header,footer,.row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}header{background:#102e36;color:white;padding:13px 20px;gap:15px}header b{font-size:21px;letter-spacing:-.7px}em{color:#7ee1c0;font-style:normal}header small{margin-left:auto;color:#ffdd96}main{display:flex;flex:1;min-height:0}aside{width:314px;overflow:auto;background:white;border-left:1px solid #d5e0e5;padding:16px}article{display:flex;flex-direction:column;flex:1;min-width:0;background:radial-gradient(ellipse at 50% 40%,#fff,#e3edf2)}nav,.strip{padding:10px 14px}button,select{font:inherit;cursor:pointer;background:white;border:1px solid #c9d8de;color:inherit;border-radius:8px;padding:7px 10px}button:hover,.on{background:#d9f3ed;color:#005249;border-color:#72baae}button:focus-visible{outline:3px solid #e8ab57}button:disabled{opacity:.55}nav button.on,#play{color:white;background:#066e64;border-color:#066e64}
.stage{position:relative;min-height:0;flex:1}canvas,svg{position:absolute;height:100%;width:100%;touch-action:none}canvas{cursor:grab}canvas:active{cursor:grabbing}svg{pointer-events:none}#hint{position:absolute;left:8px;top:3px;color:#476570;font-size:12px;pointer-events:none}footer{background:white;padding:12px 20px;border-top:1px solid #d5e0e5}input{accent-color:#057b70}footer input{min-width:40px;flex:1}#pct{font:14px monospace;min-width:47px}h2{font-size:17px;margin:6px 0}p{font-size:13px;margin:6px 0;color:#415d67}.eyebrow{font:bold 11px monospace;color:#557480;letter-spacing:1px;text-transform:uppercase}#measure{font-weight:bold;font-size:15px}#tag{color:#91540c;background:#fff2d6;padding:4px 8px;display:inline-block;font-size:12px;border-radius:5px;margin:6px 0}.part{display:flex;gap:6px;align-items:center}.part button{flex:1;display:flex;align-items:center;gap:8px;text-align:left;border-color:transparent;padding:5px 7px;font-size:13px}.part button.on{border-color:#6ec6ba}.part i{width:11px;height:11px;border-radius:3px}.part input{width:16px;height:16px}.strip{font-size:12px;gap:6px}.strip button{padding:6px 10px}.strip span{color:#496673;margin-left:auto}hr{border:none;border-top:1px solid #dce5e9;margin:15px 0}#error{background:#fcf1d8;padding:8px 18px}#tip{position:absolute;pointer-events:none;background:#123945;color:white;border-radius:6px;padding:4px 9px}
@media(max-width:850px){main{flex-direction:column}aside{border-left:none;border-top:1px solid #d5e0e5;width:100%;height:28dvh;padding:9px 13px}#parts{display:grid;grid-template-columns:repeat(2,1fr)}article{min-height:0}header{gap:7px;padding:7px 12px}header b{font-size:16px}header small{font-size:10px}nav.row,.strip.row,footer{padding:5px;gap:4px}button,.strip button{font-size:12px;padding:5px 7px}.strip span{display:none}#hint{font-size:10px}#pct{min-width:38px;font-size:11px}footer input{width:50px}h2{font-size:15px}.part button{font-size:12px}}
#variants{padding:10px 12px 0}#variants button{flex:1;font-weight:650}#variants .on{background:#163e49;color:white}#metrics{font-size:13px;border-radius:8px;background:#e2f1ef;padding:10px;margin-bottom:12px}#metrics b{font-size:16px}#compare{width:100%;font-size:12px;text-align:right;margin-bottom:10px}#compare th:first-child{text-align:left}#compare tr.on{color:#006d65} @media(max-width:850px){#variants{padding:4px}#variants button{font-size:12px}#metrics{margin-bottom:5px;padding:4px}#metrics b{font-size:13px}#compare{margin-bottom:4px}}</style></head>
<body><header><b>Open<em>VO₂</em></b> Compact · V0.8 <small>Gesperrter Querschnitt · keine Atemversuche · keine Zelle</small></header>
<div id="error">CAD wird geladen …</div>
<main><article>
<div class="row" id="variants"><button id="a0">A8 · Zurückgesetzt</button><button id="a1">A7 · Vergleich</button></div>
<nav class="row"><button id="v0">Montage</button><button id="v1">Innen</button><button id="v2">Profil</button><button id="v3">Akku</button><button id="v4">Zerlegung</button><button id="home">↺</button></nav>
<div class="stage"><canvas id="c" aria-label="Interaktive Geräteansicht"></canvas><svg id="svg"></svg><div id="hint"></div><div hidden id="tip"></div></div>
<div class="row strip"><button id="cut">Deckel</button><button id="wire">Schwerpunkt</button><button id="tags">Namen</button><button id="dim">Maße</button><button id="minus">−</button><button id="plus">+</button><span>Ziehen dreht · Rad montiert · Umschalt + Rad zoomt</span></div>
</article><aside id="panel"><div id="metrics"></div><table id="compare"></table><div class="eyebrow" id="section"></div><h2 id="name"></h2><div id="measure"></div><div id="tag"></div><p id="desc"></p>
<div class="row"><button id="solo">Einzeln</button><button id="back">Alle zeigen</button></div><hr>
<div class="eyebrow">Baugruppen · ein- und ausblenden</div><div id="parts"></div>
<hr><p>Maße in mm. X = nach vorn, Y = seitlich, Z = oben. Massen und Schwerpunkt sind Schätzungen. Bauteile und Einbaulagen sind Entwürfe. Kein Funktions- oder Sicherheitsnachweis.</p>
<p>matluck / VO2Max_v2 · GPLv3</p></aside></main>
<footer><button id="openAll">Zerlegt</button><input id="pos" type="range" min="0" max="100" aria-label="Montagegrad"><button id="closeAll">Montiert</button><output id="pct"></output><button id="play">▶ Ablauf</button></footer>
<script>
'use strict';
// matluck / VO2Max_v2 · GPLv3 · Layout only
const $=id=>document.getElementById(id),c=$('c'),ctx=c.getContext('2d');
const oldInfo=[
['Maskenreferenz','Form V0.6','Schematische Schale mit Polster und zylindrischer Buchse. Der Maskenbezug liegt 89 mm hinter dem Geräteanschluss. 75 g inklusive gedachter Bebänderung sind eine Annahme.'],
['Seitenbügel','Lastpfad als Konzept','Vier Schlitze veranschaulichen die Position der Tragepunkte. Bänder, Befestigung an der Maske, Schnelllösung und Lastverteilung sind offen.'],
['Querträger','Bauraum','Vorgesehene Abstützung des Gehäuses. Die Kontaktflächen sind nicht verschraubt. Keine nachgewiesene Rückhaltung oder Stabilität.'],
['Blindstopfen','Gesperrt','Massiver Platzhalter am 22F-Symbol. Kein durchgängiger Luftweg und keine genormte Passung.'],
['Messkopfreserve','Gesperrt','Verschlossener Formkörper. Kein aktiver Messkopf. Ventile, Probenführung und Druckanschlüsse sind nicht ausgelegt.'],
['Rahmen','CAD-Modell','Gemeinsamer Innenring und umlaufende Wand. Die Platinen schweben auf gedachten Befestigungsebenen. Keine Halter, Dichtungen oder elektrischen Verbindungen.'],
['SEN0322','Nennhülle aus V0.6','37 × 27 × 24,5 mm. Position von Stecker und Zelle schematisch. Es fehlt ein Nachweis, wie das Gas zur Zelle gelangt.'],
['Differenzdruck','Platzbedarf geschätzt','Symbol für SDP811 mit zwei Stutzen. Leitungen und Freiraum für die Schlauchmontage fehlen.'],
['ESP32','Kompakte Sonderplatine','30 × 20 mm als Wunschmaß für eine neue Platine. Keine geprüfte Bestückung. USB, Antenne und Umweltsensor sind Platzhalter.'],
['Wechselmodul','Nur Attrappe','46 × 24 × 16,4 mm mit Markierung. Keine echte Zelle einsetzen. Arretierung, elektrische Isolation, Kontakte und Temperaturüberwachung sind offen.'],
['Deckel I','Separate Abdeckung','Nach vorne abnehmbar. Die Trennlinie soll den Zugriff erleichtern. Schrauben und Befestigungspunkte fehlen.'],
['Deckel II','Akkuseite','Für den Zugang zur Attrappe nur diese Platte ausblenden.']
];
let info=oldInfo;
const newInfo=oldInfo.slice();
newInfo[4]=['Messkopfreserve','Massiv gesperrt','Der Volumenvergleich Ø 18 × 8 mm ist ein massiver Körper. Keine Gasführung.'];
newInfo[5]=['Rahmen','Geteilte Schalen','Je zwei rückseitige Auflagen pro Modul und zwei Deckelbohrungen je Seite. Rückhaltung, Kabel und Dichtungen fehlen.'];
newInfo[6]=['SEN0322','DFRobot','37 × 27 × 24,5 mm. 11,5 mm bis zum Deckel. Stecker und Zelle schematisch. Gaszugang offen.'];
newInfo[7]=['Differenzdruck','Sensirion SDP811-500Pa','29 × 18 × 27,05 mm. Nur 8,95 mm bis zum Deckel. Stutzen schematisch. Schlauchmontage ungeklärt.'];
newInfo[8]=['ESP32','Seeed XIAO ESP32C3','21 × 17,8 mm. Höhe 5,6 mm angenommen. Antenne und Umweltmodule noch ohne Platz.'];
newInfo[10]=['Deckel I','Sensorseite','Zwei Bohrungen im Abstand 76 mm. Schrauben und Gewinde offen.'];
const presets=[
['Aufbau an der Maske','Die Messkopfreserve sitzt mittig zwischen den Modulen. Seitenbügel zeigen, wo Lasten zusätzlich abgestützt werden könnten. Die orange Sperre verhindert einen durchgängigen Atemweg.'],
['Bauraum von vorn','A8 verwendet aktualisierte Modulhüllen. Die Gehäusemaße im Vergleich oben gelten ohne Bügel und Maskenschale. Bauteile antippen für Nennmaße.'],
['Seitenansicht','Das Kreuz markiert den geschätzten Schwerpunkt. Die Linie vom angenommenen Auge streift die obere Gehäusekante. Der Winkel vergleicht nur Gehäuse. Maskenrand, Haltung und Anatomie sind nicht berücksichtigt.'],
['Zugang zur Attrappe','Deckel II ist ausgeblendet. Die orange Attrappe lässt sich im Modell gerade nach vorne entnehmen. Mit dem Regler lässt sich nur dieses Modul bewegen.'],
['Explosionsansicht','Die Komponenten sind zur Übersicht auseinandergezogen. Die Reihenfolge ist illustrativ. Der CAD-Test prüft die gerade Entnahme nach Abnahme der zugehörigen Deckel.']
];
let datasets,variant=0,model;
const offsets=[[-90,0,0],[-45,0,0],[-22,0,0],[-22,0,0],[0,0,0],[0,0,0],[65,0,0],[65,0,0],[65,0,0],[65,0,0],[139,0,0],[139,0,0]];
let W,H,S,ratio,depth,ids,shade,img,scale,ox,oy,M=[],groups=[],rgb=[],vis=[],scene=0,sel=-1,one=false,cut=false,wire=true,tags=true,dim=false,m=1,goal=1,az,el,zoom=1,px=0,py=0,raf=0,prev=0,auto=false,project,bounds;
const all=info.map((_,i)=>i);
function unpack([nv,nt,b64]){
 const bytes=Uint8Array.from(atob(b64),x=>x.charCodeAt(0));
 const v=Float32Array.from(new Int32Array(bytes.buffer,0,nv*3),x=>x/100);
 return {v,t:new Uint16Array(bytes.buffer,nv*12,nt*3),q:new Float32Array(v.length)}
}
function merge(boxes){
 return Array.from({length:6},(_,k)=>(k%2?Math.max:Math.min)(...boxes.map(b=>b[k])))
}
function init(items){
 datasets=items;
 for(let k=0;k<2;k++)$('a'+k).onclick=()=>switchTo(k);
 switchTo(0,true);
 
 all.forEach(i=>{
 $('parts').insertAdjacentHTML('beforeend','<div class="part"><input type="checkbox" id="ch'+i+'" aria-label="'+info[i][0]+'"><button id="part'+i+'"><i style="background:'+groups[i].color+'"></i>'+String(i+1).padStart(2,'0')+' '+info[i][0]+'</button></div>');
 $('part'+i).onclick=()=>pick(i);
 $('ch'+i).onchange=e=>{vis[i]=e.target.checked;if(!vis.some(Boolean))vis[i]=true;sel=-1;one=false;ui()}
 });
 $('error').hidden=true;preset(0);size();new ResizeObserver(size).observe(c)
}
function switchTo(k,first=false){
 variant=k;info=k?oldInfo:newInfo;model=datasets[k];let raw=model.data;
 M=raw.map(([g,col,b,whole])=>({g,col,b,whole:unpack(whole),half:null}));
 rgb=M.map(o=>o.col.slice(1).match(/../g).map(x=>parseInt(x,16)));
 groups=all.map(i=>{let objs=M.filter(o=>o.g===i);return {b:merge(objs.map(o=>o.b)),color:objs[0].col}});
 datasets.forEach((v,j)=>$('a'+j).classList.toggle('on',j===k));
 const a=model.stats;
 $('metrics').innerHTML='<b>'+a[0]+' · '+a[1]+' × '+a[2]+' × '+a[3]+' mm</b><br>B × H × Überstand ab Buchse<br>Schätzung inkl. Maske '+a[5]+' g · '+a[9]+' Nm';
 $('compare').innerHTML='<tr><th>Modell</th><th>Anbau</th><th>Höhe</th><th>Moment</th></tr>'+datasets.map(({stats:s,lids:l},i)=>'<tr class="'+(k===i?'on':'')+'"><th>'+s[0]+'</th><td>'+s[4]+' g</td><td>'+s[2]+' mm</td><td>'+s[9]+' Nm</td></tr>').join('');
 if(!first){ui();$('panel').scrollTop=0}
}
function preset(i){
 scene=i;az=[-0.89,0,-Math.PI/2,-.55,-1.05][i];el=[.27,0,0,.24,.28][i];
 vis=all.map(k=>[true,k>=4&&k<=9,true,k!==11,true][i]);
 cut=vis[10]||vis[11];wire=i===2;sel=-1;one=false;tags=true;dim=false;
 zoom=1;px=py=0;m=goal=i===4?.18:i===3?.46:1;auto=false;ui()
}
function pick(i){sel=i;if(one)vis.fill(false);vis[i]=true;ui();$('panel').scrollTop=0}
function dims(b){return [1,3,5].map(i=>String(+(b[i]-b[i-1]).toFixed(2)).replace('.',',')).join(' × ')+' mm'}
function ui(){
 const chosen=sel>=0?[sel]:all.filter(i=>vis[i]);
 $('section').textContent=sel<0?'ANSICHT 0'+(scene+1):'BAUGRUPPE '+String(sel+1).padStart(2,'0');
 $('name').textContent=sel<0?presets[scene][0]:info[sel][0];$('tag').textContent=sel<0?'Konzept · keine Fertigungszeichnung':info[sel][1]+' · ca. '+model.mg[sel]+' g';
 $('measure').textContent=dims(merge(chosen.map(i=>groups[i].b)));
 $('desc').textContent=sel<0?presets[scene][1]+(scene===2?' Gehäusewinkel '+model.stats[10]+'°.':''):info[sel][2]+(sel>=6&&sel<=9?' Zugang über Deckel '+model.lids[sel-6].map(i=>i===10?'I':'II').join(' + ')+'.':'');
 $('hint').textContent=dim?'Einbaumaße · X × Y × Z · mm':'Nur Bauraum · kein Atemweg';
 $('solo').disabled=sel<0;cut=!!(vis[10]||vis[11]);
 for(let [k,u] of Object.entries({dim,cut,wire,tags}))$(k).classList.toggle('on',u);
 presets.forEach((_,i)=>$('v'+i).classList.toggle('on',scene===i));
 all.forEach(i=>{$('ch'+i).checked=!!vis[i];$('part'+i).classList.toggle('on',i===sel)});
 $('tip').hidden=true;$('play').textContent=auto?'Ⅱ Pause':'▶ Ablauf';requestDraw()
}
function size(){
 let r=c.getBoundingClientRect();ratio=Math.min(2,Math.max(1,Math.sqrt(1150000/(r.width*r.height))));
 W=c.width=Math.round(r.width*ratio);H=c.height=Math.round(r.height*ratio);S=W*H;
 depth=new Float32Array(S);ids=new Uint8Array(S);shade=new Float32Array(S);img=ctx.createImageData(W,H);requestDraw()
}
// Orthographic software renderer with a per-pixel depth buffer. No network or GPU required.
function mesh(j,dx,dy,dz,a,e){
 const {v,t,q}=(cut&&M[j].half)||M[j].whole,sa=Math.sin(a),ca=Math.cos(a),se=Math.sin(e),ce=Math.cos(e);
 for(let i=0;i<v.length;i+=3){
 let x=v[i]+dx,y=v[i+1]+dy,z=v[i+2]+dz,f=ca*x+sa*y;
 q[i]=ox+scale*(-sa*x+ca*y);q[i+1]=oy+scale*(se*f-ce*z);q[i+2]=scale*(ce*f+se*z)}
 for(let i=0;i<t.length;i+=3){
 let u=t[i]*3,b=t[i+1]*3,d=t[i+2]*3,x=q[u],y=q[u+1],z=q[u+2],
 ax=q[b]-x,ay=q[b+1]-y,az=q[b+2]-z,bx=q[d]-x,by=q[d+1]-y,bz=q[d+2]-z,det=ax*by-ay*bx;
 if(det>=-1e-6)continue;
 let nx=ay*bz-az*by,ny=az*bx-ax*bz,nz=det;
 let light=.64+.49*Math.max(0,(.42*nx+.61*ny-.65*nz)/Math.hypot(nx,ny,nz));
 let x0=Math.max(0,Math.ceil(x+Math.min(0,ax,bx))),x1=Math.min(W-1,Math.floor(x+Math.max(0,ax,bx))),
 y0=Math.max(0,Math.ceil(y+Math.min(0,ay,by))),y1=Math.min(H-1,Math.floor(y+Math.max(0,ay,by)));
 for(let iy=y0;iy<=y1;iy++){
 let r=iy-y;
 for(let ix=x0;ix<=x1;ix++){
 let s=ix-x,l=s*by-r*bx,k=r*ax-s*ay;
 if(l>1e-5||k>1e-5||l+k<det-1e-5)continue;
 let h=z+(l*az+k*bz)/det,n=iy*W+ix;if(h>depth[n]){depth[n]=h;ids[n]=j+1;shade[n]=light}
 }}
 }}
function gap(i){return offsets[i].map(v=>v*(one||scene===3&&i!==9?0:1-m))}
function plus(a,b){return a.map((v,i)=>v+b[i])}
function corners(b){return Array.from({length:8},(_,i)=>[b[i&1],b[2+(i>>1&1)],b[4+(i>>2)]])}
function paint(){
 if(!S||!groups.length)return;
 depth.fill(-1e9);ids.fill(0);img.data.fill(0);
 let ca=Math.cos(az),sa=Math.sin(az),ce=Math.cos(el),se=Math.sin(el);
 function ortho([x,y,z]){return [-sa*x+ca*y,se*(ca*x+sa*y)-ce*z]}
 const active=all.filter(i=>vis[i]),points=active.flatMap(i=>corners(groups[i].b).map(v=>ortho(plus(v,gap(i)))));
 const low=k=>Math.min(...points.map(p=>p[k])),high=k=>Math.max(...points.map(p=>p[k]));
 const margin=dim?45:tags?33:15;
 scale=Math.max(.05,Math.min((W-2*margin*ratio)/(high(0)-low(0)),(H-(2*margin+28)*ratio)/(high(1)-low(1))))*zoom;
 ox=W/2-(low(0)+high(0))*scale/2+ratio*px;oy=H/2-(low(1)+high(1))*scale/2+ratio*(10+py);
 project=(i,x)=>{let [a,b]=ortho(plus(x,gap(i)));return [(ox+a*scale)/ratio,(oy+b*scale)/ratio]};
 M.forEach(({g},j)=>{if(vis[g])mesh(j,...gap(g),az,el)});
 for(let i=0;i<S;i++){
 let id=ids[i];if(!id)continue;
 let k=shade[i],p=rgb[id-1];
 if(ids[i-1]!==id||ids[i+1]!==id||ids[i-W]!==id||ids[i+W]!==id||Math.abs(depth[i]-depth[i-1])>5||Math.abs(depth[i]-depth[i-W])>5)k*=.62;
 if(sel>=0&&M[id-1].g!==sel)k*=.77;
 let j=i*4;img.data[j]=k*p[0];img.data[j+1]=k*p[1];img.data[j+2]=k*p[2];img.data[j+3]=255
 }
 ctx.putImageData(img,0,0);overlay(active);$('pos').value=Math.round(m*100);$('pct').textContent=Math.round(m*100)+' %'
}
function overlay(active){
 let a='',w=W/ratio,h=H/ratio;
 const line=(p,q,col,width=1,dash='')=>a+='<path d="M'+p+' L'+q+'" stroke="'+col+'" fill="none" stroke-width="'+width+'" stroke-dasharray="'+dash+'"/>';
 const dot=(p,col)=>a+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="3" fill="'+col+'" stroke="white"/>';
 const txt=(x,y,s,col='#143747')=>a+='<text x="'+x+'" y="'+y+'" font-size="'+(w<500?10:12)+'" text-anchor="middle" fill="'+col+'" stroke="#f8fbfc" stroke-width="4" paint-order="stroke" font-weight="650">'+s+'</text>';
 if(wire&&!dim&&!one&&m>.995){
 let [x,y,z]=model.stats.slice(6,9),p=project(5,[x,y,z]);
 dot(p,'#c34721');line(plus(p,[-11,0]),plus(p,[11,0]),'#b43811',2);line(plus(p,[0,11]),plus(p,[0,-11]),'#b43811',2);txt(p[0],p[1]+24,'S','#a9421a');
 if(scene===2){
 let eye=project(0,[-94,0,75]),edge=project(5,[variant===0?23.35:33.4,0,model.stats[2]/2]);
 line(eye,edge,'#ad5014',2,'5 4');dot(eye,'#ad5014');dot(edge,'#ad5014');txt((eye[0]+edge[0])/2,(eye[1]+edge[1])/2-6,model.stats[10]+'°','#ad5014')
 }
 }
 if(dim){
 let target=sel>=0?[sel]:active,b=merge(target.map(i=>groups[i].b));
 let A=[b[0],b[2],b[4]],B=[b[1],b[2],b[4]],C=[b[1],b[3],b[4]],D=[b[0],b[2],b[5]];
 for(let [s,t,k,dx,dy] of [[A,B,0,0,22],[B,C,1,18,8],[A,D,2,-23,0]]){
 let p=project(target[0],s),q=project(target[0],t),a1=plus(p,[dx,dy]),a2=plus(q,[dx,dy]);
 if(Math.hypot(p[0]-q[0],p[1]-q[1])<12)continue;
 for(let [v,u] of [[p,a1],[q,a2]]){line(v,u,'#2c6571');dot(u,'#2c6571')}
 line(a1,a2,'#2c6571');txt((a1[0]+a2[0])/2,(a1[1]+a2[1])/2+4,'XYZ'[k]+' '+ +(b[2*k+1]-b[2*k]).toFixed(2))
 }
 }else if(tags&&!one){
 let list=[[[0,'Maske'],[1,'Bügel'],[5,'Rahmen'],[4,'Sperre']],[[7,'Druck'],[6,'O₂'],[8,'ESP32'],[9,'Attrappe']],[[1,'Tragpunkt'],[5,'Gehäuse']],[[9,'Attrappe'],[10,'Deckel I']],[[0,'Maske'],[5,'Rahmen'],[9,'Attrappe'],[10,'Deckel']]][scene];
 let marks=list.filter(([i])=>vis[i]).map(([i,label])=>{
 let b=groups[i].b;
 let center=[0,2,4].map(k=>(b[k]+b[k+1])/2);
 if(i===0)center=[-61,-32,23];if(i===1)center=[-63,-46,19];
 if(i===5)center=[variant===0?-5:17,-model.stats[1]/2,0];if(i===4)center=[model.stats[3],0,0];
 if(i===10)center=[variant===0?23:33,35,0];
 if(i>=6&&i<=9)center[0]=b[1];
 return [project(i,center),label]
 });
 for(let side of [0,1]){
 let part=marks.filter(([p])=>+(p[1]>h/2)===side).sort((a,b)=>a[0][0]-b[0][0]);
 part.forEach(([p,s],j)=>{let x=w*(j+.5)/part.length,y=side?h-8:35;line(p,[x,y+(side?-12:5)],'#567384',1,'3 3');dot(p,'#184b58');txt(x,y,s)})
 }
 }
 $('svg').innerHTML=a
}
function requestDraw(){if(!raf)raf=requestAnimationFrame(loop)}
function loop(t){
 raf=0;let dt=Math.min(60,t-prev||16);prev=t;
 if(auto){m+=Math.sign(goal-m)*Math.min(Math.abs(goal-m),dt/3200);if(m===goal){auto=false;$('play').textContent='▶ Ablauf'}}
 else m+=(goal-m)*(1-Math.exp(-dt/105));
 if(Math.abs(m-goal)<.0002&&!auto)m=goal;
 paint();if(m!==goal)requestDraw()
}
function mount(x,play=false){
 if(one){preset(scene)}

 dim=false;auto=play;goal=Math.max(0,Math.min(1,x));ui()
}
function step(d){if(one||dim||(goal===1&&m>.999&&d>0)){mag(Math.exp(d))}else if(d<0&&zoom>1)mag(Math.max(1/zoom,Math.exp(d)));else mount(goal+d)}
function mag(k){zoom=Math.min(6,Math.max(.35,zoom*k));requestDraw()}
presets.forEach((_,i)=>$('v'+i).onclick=()=>preset(i));
$('home').onclick=()=>preset(scene);
$('cut').onclick=()=>{if(one)preset(scene);let v=!(vis[10]||vis[11]);vis[10]=vis[11]=v;if(!vis.some(Boolean))vis.fill(true);sel=-1;ui()};
$('wire').onclick=()=>{wire=!wire;ui()};
$('tags').onclick=()=>{tags=!tags;ui()};
$('dim').onclick=()=>{dim=!dim;if(dim){m=goal=1;auto=false;az=-1;el=.55;zoom=1;px=py=0}ui()};
$('solo').onclick=()=>{one=true;vis=all.map(i=>i===sel);px=py=0;zoom=1;ui()};
$('back').onclick=()=>{preset(0);vis.fill(true);ui()};
$('minus').onclick=()=>mag(.8);$('plus').onclick=()=>mag(1.25);
$('pos').oninput=e=>{m=+e.target.value/100;mount(m)};
$('play').onclick=()=>auto?mount(m):mount(m>.5?0:1,true);
$('openAll').onclick=()=>mount(0);$('closeAll').onclick=()=>mount(1);
c.onwheel=e=>{e.preventDefault();let d=Math.max(-.2,Math.min(.2,-e.deltaY*(e.deltaMode?.04:.00125)));if(e.shiftKey)mag(Math.exp(d));else step(d)};
c.oncontextmenu=e=>e.preventDefault();
let fingers=new Map(),moving=false;
function hit(e){let r=c.getBoundingClientRect();return M[ids[Math.floor((e.clientY-r.top)*ratio)*W+Math.floor((e.clientX-r.left)*ratio)]-1]?.g??-1}
c.onpointerdown=e=>{c.setPointerCapture(e.pointerId);fingers.set(e.pointerId,[e.clientX,e.clientY]);moving=fingers.size>1;$('tip').hidden=true};
c.onpointermove=e=>{
 let last=fingers.get(e.pointerId);
 if(!last){let j=hit(e),tip=$('tip');tip.hidden=j<0;if(!tip.hidden){tip.textContent=info[j][0];tip.style.left=Math.max(0,Math.min(e.offsetX+12,c.clientWidth-180))+'px';tip.style.top=Math.max(0,e.offsetY-35)+'px'}return}
 let dx=e.clientX-last[0],dy=e.clientY-last[1];if(!moving&&Math.hypot(dx,dy)<3)return;moving=true;
 if(fingers.size===2){let other=[...fingers.values()].find(x=>x!==last);step((Math.hypot(e.clientX-other[0],e.clientY-other[1])-Math.hypot(last[0]-other[0],last[1]-other[1]))*.006)}
 else if(e.buttons===2||e.shiftKey){px+=dx;py+=dy}
 else{az-=dx*.009;el=Math.max(-1.57,Math.min(1.57,el+dy*.009))}
 fingers.set(e.pointerId,[e.clientX,e.clientY]);requestDraw()
};
c.onpointerup=e=>{fingers.delete(e.pointerId);if(!moving){let j=hit(e);if(j>=0)pick(j)}};
c.onpointercancel=e=>fingers.delete(e.pointerId);c.onpointerleave=()=>$('tip').hidden=true;
async function loadCAD(){
 const bytes=Uint8Array.from(atob('@@MESH@@'),x=>x.charCodeAt(0));
 const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
 init(await new Response(stream).json())
}
loadCAD().catch(e=>{$('error').textContent='CAD nicht geladen. Datei lokal in einem aktuellen Edge oder Chrome öffnen. '+e.message});
</script></body></html>
