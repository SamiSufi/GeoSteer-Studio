const assert=require('node:assert/strict'), E=require('./engine');
for(const key of Object.keys(E.scenarios)){
  let a=E.create(key),b=E.create(key);for(let i=0;i<100;i++){E.step(a,E.advise(a).command);E.step(b,E.advise(b).command);}
  assert.deepEqual(a.history,b.history);assert.equal(a.history.length,101);assert.equal(a.history.at(-1).md,1000);assert.equal(a.done,true);assert(a.stats.pay>=0&&a.stats.pay<=1000);assert(a.stats.maxDls<=3.00000001);assert(a.history.every(p=>Number.isFinite(p.z)&&p.base>p.top&&p.sigma>0));
  let hold=E.create(key);while(!hold.done)E.step(hold,0);console.log(key,'copilot pay',a.stats.pay/10+'%','hold pay',hold.stats.pay/10+'%');
}
let p=E.survey({x:0,z:0,md:0,inc:90},90);assert(Math.abs(p.x-10)<1e-9&&Math.abs(p.z)<1e-9);assert.equal(E.survey({x:0,z:0,md:0,inc:90},91).dls,3);console.log('All engine checks passed.');
