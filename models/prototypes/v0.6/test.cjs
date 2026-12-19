/* SPDX-License-Identifier: GPL-3.0 · Node 20+ · Offline renderer checks */
const fs=require('fs'),assert=require('assert'),els={};
let w=860,h=556;
const em=()=>({classList:{toggle(){}},insertAdjacentHTML(){},getBoundingClientRect:()=>({width:w,height:h,left:0,top:0}),getContext:()=>({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)}),putImageData(){}})});
const document={getElementById:x=>els[x]??=em()},requestAnimationFrame=()=>1,ResizeObserver=class{observe(){}};
eval(fs.readFileSync('OpenVO2-V06.html','utf8').split('<script>')[1].split('</script>')[0].split('loadCAD().catch')[0]+ `
loadCAD().then(()=>{
assert.equal(M.length,28);assert.equal(groups.length,18);
function snap(k){
 paint();assert(ids.some(id=>id>0));assert(!/NaN|undefined/.test($('svg').innerHTML));
 if(process.argv.includes('--preview')){
 fs.writeFileSync(k+'.rgba',img.data);
 fs.writeFileSync(k+'.svg','<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'">'+$('svg').innerHTML+'</svg>');
 console.log(k,W,H)}
}
for(let i=0;i<5;i++){preset(i);snap('view'+i)}
preset(0);$('openAll').onclick();m=goal;snap('explode');
$('closeAll').onclick();m=goal;snap('closed');
for(let i=0;i<18;i++){pick(i);$('solo').onclick();paint();assert(ids.some(v=>v>0),'hidden '+i)}
preset(1);pick(1);$('dim').onclick();snap('size');
w=360;h=294;size();preset(0);snap('mobile');console.log('PASS')
}).catch(e=>{console.error(e);process.exitCode=1})
`)
