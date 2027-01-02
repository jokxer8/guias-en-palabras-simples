import assert from 'node:assert/strict';
let n=0;
function check(a,b){assert.deepEqual(a,b);n++}
const guard=(d,m=1)=>d>=m;
const bad=(d,m=1)=>d>m;
check([0,1,3].map(d=>guard(d)),[false,true,true]);
check(bad(1),false);check(guard(1),true);
check([1,2,4].map(d=>guard(d,2)),[false,true,true]);
check([17,18,19].map(d=>guard(d,18)),[false,true,true]);
let ultimo='Sin envío';
function guardar(cantidad,min=1,max=5){
  if(cantidad===null || !Number.isInteger(cantidad) || cantidad<min || cantidad>max)return ultimo;
  return ultimo='Guardado: '+cantidad;
}
check([null,3,0,1,5,6,2.5].map(x=>guardar(x)),['Sin envío','Guardado: 3','Guardado: 3','Guardado: 1','Guardado: 5','Guardado: 5','Guardado: 5']);
check([null,1,2,4,6,7,3.5].map(x=>Number.isInteger(x)&&x>=2&&x<=6),[false,false,true,true,true,false,false]);
check(2.5>0&&2.5<=5,true);check(guardar(2.5),'Guardado: 5');
ultimo='Sin envío';check([2,5,4,null].map(x=>guardar(x,1,4)),['Guardado: 2','Guardado: 2','Guardado: 4','Guardado: 4']);
console.log(n+' contrastes JS independientes; no Angular');
