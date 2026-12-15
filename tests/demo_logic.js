// Executes the standalone page with a minimal DOM stub. No rendering.
const fs=require('fs'),vm=require('vm'),assert=require('assert')
const elements={}
function elem(){return {innerHTML:'',setAttribute(){},appendChild(){}}}
const doc={getElementById(id){return elements[id]??=elem()},querySelector(){return elem()},createElement:elem,addEventListener(){}}
let tick
const html=fs.readFileSync(__dirname+'/../Irrigation-Demo.html','utf8')
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:doc,setInterval(f){tick=f}})
for(let i=0;i<6;i++)for(let j=0;j<2;j++)elements['p'+i+j].value=i===0||i===3?24:60
tick()
const check=n=>assert.equal(elements.stats.textContent,n+' of 6 valves open')
check(2)
elements.rain.onclick();check(0)
elements.rain.onclick();check(2)
elements.b0.onclick()
for(let i=0;i<12;i++)tick()
check(1)
for(let i=0;i<50;i++)tick()
check(0)
elements.b0.onclick();check(1)
elements.p00.value=99;tick();check(0)
elements.run.onclick()
const t=elements.clock.textContent
tick();assert.equal(elements.clock.textContent,t)
console.log('Offline logic passed: rain, reconnect, timeout, lockout, slider and pause')
elements.camp.onclick()
;[25,66.3,0,0,31.5,0].forEach((v,k)=>{for(let i=0;i<2;i++)elements['p'+k+i].value=v})
elements.run.onclick()
tick()
check(4)
assert(elements.m4.textContent.includes('differs from model'))
console.log('Replay mismatch explicitly marked')
