/* OpenVO2, Node.js 18+, no dependencies. Run node test.cjs */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/OpenVO2.html','utf8');
const code=html.split('<script>')[1].split('</script>')[0];
const elements={},labels=[...html.matchAll(/data-i="([^"]+)"/g)].map(m=>({dataset:{i:m[1]}}));
for(const [tag,id] of html.matchAll(/<[^>]+\bid="([^"]+)"[^>]*>/g)){
 assert(!elements[id]);elements[id]={value:tag.match(/value="([^"]*)"/)?.[1]??'',validity:{valid:true},dataset:{},clientWidth:660};
}
elements.pointer={};elements.lang.selectedIndex=0;elements.lang.value='de';elements.mode.value='auto';elements.step.value='10';
const buttons=['fit','zwo','csv','mrc','erg','json'].map(ext=>({dataset:{ext}}));
const document={getElementById:id=>elements[id],documentElement:{},querySelectorAll:s=>s==='[data-i]'?labels:buttons};
const run=vm.createContext({document,window:{addEventListener(){}},console,assert,labels,elements,buttons});
vm.runInContext(code,run);
vm.runInContext(`
assert.equal(p.peak,420);assert.equal(p.total,1320);assert.equal(p.expected,600);
assert.equal(p.list.length,75);assert.equal(p.power[900],420);
assert.equal(Math.max(...p.power),475);assert.equal(p.power[1020],72);
for(let i=0;i<6;i++){$('lang').selectedIndex=i;translate();assert(labels.every(x=>!!x.textContent))}
assert(dictionary.every(x=>x.length===7));
for(const step of [0,10,20,30,60])for(const peak of [null,425,390])for(const reserve of [0,2]){
 let z=build({...defaults,step,peak,reserve});
 assert.equal(z.list.reduce((a,b)=>a+b.d,0),z.total);
 assert(z.power.every(Number.isFinite));
 assert.deepEqual(build(protocol(exportData(z,'json'))).list,z.list);
 assert.equal(exportData(z,'csv').trim().split('\\n').length,z.total+1);
 for(let ext of ['erg','mrc'])assert.equal(exportData(z,ext).trim().split('\\n').length,z.list.length*2+9);
 assert(exportData(z,'zwo').includes('</workout_file>'));
 if(!step){assert.throws(()=>fit(z));continue}
 const bytes=fit(z),d=new DataView(bytes.buffer);
 assert.equal(crc(bytes),0);assert.equal(crc(bytes.slice(0,14)),0);
 assert.equal(bytes.length,d.getUint32(4,true)+16);assert.equal(bytes[36],5);
 let i=14+(6+5*3)+14+(6+3*3);
 assert.equal(d.getUint16(i+2,true),z.list.length);i+=20+6+8*3;
 z.list.forEach((s,j)=>{assert.equal(bytes[i],2);assert.equal(d.getUint16(i+1,true),j);
 assert.equal(d.getUint32(i+4,true),s.d*1000);assert.equal(bytes[i+8],4);
 for(let k of [13,17])assert.equal(d.getUint32(i+k,true)-1000,s.a);i+=22});
 assert.equal(i,bytes.length-2);assert.throws(()=>readFIT(bytes))
}
const z=build({...defaults,mode:'manual',ftp:null,peak:410});
assert.throws(()=>exportData(z,'zwo'));assert.equal(z.peak,410);
assert.throws(()=>build({...defaults,peak:100}));assert.throws(()=>build({...defaults,ftp:0}));
assert.throws(()=>protocol('{}'));assert.throws(()=>clean(readCSV(exportData(p,'csv'))));
const obs=clean(readCSV('elapsed_s;power_w;hr_bpm\\n302;120;120\\n312;130;133\\n314;;140'));
const comparison=compare(p,obs,2);
assert.equal(comparison.mae,2.5);assert.equal(comparison.n,2);assert.equal(comparison.hr,140);
const b=[64,0,0,0,0,1,0,1,0,0,4,65,0,0,20,0,3,253,4,134,7,2,132,3,1,0,1,56,1,0,0,120,0,132,1,57,1,0,0,255,255,135];
const a=[12,16,0,0,b.length,0,0,0,46,70,73,84,...b],c=crc(a),bytes=Uint8Array.from([...a,c&255,c>>8]);
assert.deepEqual(readFIT(bytes),[[0,120,132],[1,null,135]]);bytes[21]^=1;assert.throws(()=>readFIT(bytes));
$('mode').value='manual';$('fields').oninput();$('step').value='0';render();assert(buttons[0].disabled);
$('rate').value='0';render();assert.equal(p,null);$('reset').onclick();assert.equal(p.total,1320);
console.log('PASS: 6 languages, 30 profiles, 6 formats, FIT records/CRC, CSV gaps, alignment, form states')
`,run)
