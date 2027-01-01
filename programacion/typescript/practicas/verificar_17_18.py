"""Procesos Node aislados; extracción de bloques literales, no tsc."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,re
root=Path(__file__).resolve().parents[1]
def block(n):return re.findall(r'~~~typescript\n(.*?)\n~~~',next((root/'capitulos').glob(f'{n}-*.md')).read_text(),re.S)[0]
with TemporaryDirectory() as tmp:
    target=Path(tmp)/'main.ts'
    def run(code,expected):
        target.write_text(code)
        r=subprocess.run(['node',str(target)],capture_output=True,text=True)
        assert r.returncode==0 and r.stdout.strip().splitlines()==expected,(r.returncode,r.stdout,r.stderr)
    a,b=block(17),block(18)
    run(a,['0','pendiente de dato','5'])
    run(a.replace('f.dias === null','!f.dias'),['pendiente de dato','pendiente de dato','5'])
    run(a,['0','pendiente de dato','5'])
    run(b,['false true true true false'])
    run(b.replace('n <= 4','n < 4'),['false true true false false'])
    run(b,['false true true true false'])
    r='interface Reserva{plazas:number|null} function f(r:Reserva){if(r.plazas===null)return "sin confirmar";if(r.plazas===0)return "llena";return "disponible"} console.log([null,0,3,6,1].map(plazas=>f({plazas})).join(","))'
    run(r,['sin confirmar,llena,disponible,disponible,disponible'])
    run(r.replace('r.plazas===null','!r.plazas'),['sin confirmar,sin confirmar,disponible,disponible,disponible'])
    g='function primero<T>(a:T[]):T|null{if(a.length===0)return null;return a[0]} console.log(JSON.stringify([primero([0,4]),primero(["A","B"]),primero<number>([]),primero(["","B"])]))'
    run(g,['[0,"A",null,""]'])
    run(g.replace('a.length===0','!a[0]'),['[null,"A",null,null]'])
    run('class Tarifa{precio:number;constructor(precio:number){this.precio=precio}importe(u:number){return u*this.precio}} const a=new Tarifa(4),b=new Tarifa(7),c=new Tarifa(9); console.log(a.importe(0),a.importe(3),b.importe(0),b.importe(3),c.importe(0),c.importe(3),a.importe(3))',['0 12 0 21 0 27 12'])
    h='function acepta(n:number):boolean{return n>=2&&n<=6} console.log([1,2,4,6,7,3,8].map(acepta).join(","))'
    run(h,['false,true,true,true,false,true,false'])
    run(h.replace('n<=6','n<6'),['false,true,true,false,false,true,false'])
    (Path(tmp)/'regla.ts').write_text('export function acepta(n:number):boolean{return n>=2&&n<=6}')
    run('import {acepta} from "./regla.ts";console.log([1,2,4,6,7].map(acepta).join(","))',['false,true,true,true,false'])
    (Path(tmp)/'dependencia.mjs').write_text('export function calcular(n){return n*3}')
    (Path(tmp)/'dependencia.d.mts').write_text('export function calcular(n:number):number;')
    dep='import {calcular} from "./dependencia.mjs"; function estimar(n:number):number{return calcular(n)} console.log([0,2,5,4].map(estimar).join(","))'
    run(dep,['0,6,15,12'])
    (Path(tmp)/'dependencia.mjs').write_text('export function calcular(n){return n*2}')
    run(dep,['0,4,10,8'])
    (Path(tmp)/'dependencia.mjs').write_text('export function calcular(n){return n*3}')
    run(dep,['0,6,15,12'])
    j='interface Pedido{cantidad:number|null;precio:number} function f(p:Pedido):number|null {if(p.cantidad===null)return null;if(p.cantidad<0||p.cantidad>5)return null;return p.cantidad*p.precio} const q={cantidad:2,precio:4};console.log(JSON.stringify([...([null,-1,0,2,5,6].map(cantidad=>f({cantidad,precio:3}))),f(q),q.cantidad,q.precio]))'
    run(j,['[null,null,0,6,15,null,8,2,4]'])
    run(j.replace('p.cantidad===null','!p.cantidad'),['[null,null,null,6,15,null,8,2,4]'])
    run(j.replace('p.cantidad>5','p.cantidad>=5'),['[null,null,0,6,null,null,8,2,4]'])
    run(j,['[null,null,0,6,15,null,8,2,4]'])
print('21 procesos Node: 6 literales y variantes/restauraciones; 15 contrastes de comportamiento. Sin tsc.')
