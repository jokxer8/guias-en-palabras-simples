import assert from 'node:assert/strict';
let n=0;
function check(a,b){assert.deepEqual(a,b);n++}
const padre={ficha:{id:7,nombre:'Mapa'}};
let ficha=padre.ficha;
ficha={id:9,nombre:'Otro'};check(padre.ficha.id,7);
ficha=padre.ficha;ficha.nombre='Libro';check(padre.ficha.nombre,'Libro');
const emite=(locales)=>locales.codigo;
check(emite({id:11}),undefined);check(emite({codigo:11}),11);check(emite({codigo:25}),25);
const valid=(x,min,max)=>x.length>=min&&x.length<=max;
check(['','AB','ABC','ABCDEF','ABCDEFG'].map(x=>valid(x,3,6)),[false,false,true,true,false]);
check(['','A','AB','ABCD','ABCDE'].map(x=>valid(x,2,4)),[false,false,true,true,false]);
let ultimo='Sin envío';
function guardar(x,min=3,max=5){if(valid(x,min,max))ultimo=x;return ultimo}
check(['ABC','AB','ABCDE','ABCDEF'].map(x=>guardar(x)),['ABC','ABC','ABCDE','ABCDE']);
check(valid('AB',3,5),false);check(valid('ABC',3,5),true);
console.log(n+' contrastes JS independientes; no AngularJS ni digest');
