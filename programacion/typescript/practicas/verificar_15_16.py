"""Comprobaciones literales Node.js sin comprobación estática; no tsc."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import re
root=Path(__file__).resolve().parents[1]
def block(n):
    p=next((root/'capitulos').glob(f'{n}-*.md'))
    return re.findall(r'~~~typescript\n(.*?)\n~~~',p.read_text(),re.S)[0]
with TemporaryDirectory() as tmp:
    path=Path(tmp)/'main.ts'
    def run(code,expected=None,error=None):
        path.write_text(code)
        r=subprocess.run(['node',str(path)],capture_output=True,text=True)
        if error:
            assert r.returncode!=0 and error in r.stderr,(r.returncode,r.stderr)
        else:
            assert r.returncode==0 and r.stdout.strip().splitlines()==expected,(r.stdout,r.stderr)
    a=block('15'); b=block('16')
    run(a,['pruebas correctas'])
    run(a.replace('n <= 6','n < 6'),error='Error: máximo')
    run(a,['pruebas correctas'])
    run(b,['0','6'])
    run(b.replace('[3, 0, 4]','[0, 5, 4]'),['5','0'])
    run(b.replace('lista[1]','lista[0]'),['3','6'])
    run(b,['0','6'])
    # Casos independientes de diseño (TS ejecutado por Node, no verificación estática)
    run('function f(n:number):boolean {return n>=2 && n<=5} console.log([1,2,4,5,6].map(f).join(","))',['false,true,true,true,false'])
    run('function f(n:number):boolean {return n>2 && n<=5} console.log([1,2,4,5,6].map(f).join(","))',['false,false,true,true,false'])
    run('function f(n:number|null):string {return n===null?"sin dato":String(n)} console.log([null,0,5].map(f).join(","))',['sin dato,0,5'])
    run('function f(n:number|null):string {return !n?"sin dato":String(n)} console.log([null,0,5].map(f).join(","))',['sin dato,sin dato,5'])
    run('function f(n:number|null):string {return n===null?"sin dato":String(n)} console.log([null,0,9].map(f).join(","))',['sin dato,0,9'])
    run('function f(n:number):number {return n*2} console.log([0,3,8].map(f).join(","));console.log([0,3,8].join(","))',['0,6,16','0,3,8'])
    run('const a:number[]=[4,0,7];function f(n:number,p:number){return n*p} console.log([f(a[2],3),f(a[1],3)].join(","));a[2]=2;console.log([f(a[2],3),f(a[1],3)].join(","))',['21,0','6,0'])
    run('function f(n:number){return n*7} console.log(f(2)+f(5));console.log(f(2)+f(0))',['49','14'])
    run('class Ficha{pendientes:number;constructor(n:number){this.pendientes=n}total(){return this.pendientes}}function etiqueta(){return class extends Ficha{etiqueta(){return "Reservas: "+String(this.total())}}} const C=etiqueta();console.log(new C(0).etiqueta());console.log(new C(6).etiqueta());console.log(new C(6).total())',['Reservas: 0','Reservas: 6','6'])
    run('function f(n:number){return n>=1&&n<=6}console.log([0,1,4,6,7].map(f).join(","));function g(n:number){return n>=1&&n<6}console.log([0,1,4,6,7].map(g).join(","))',['false,true,true,true,false','false,true,true,false,false'])
print('17 procesos Node completados; 1 fallo esperado. Sin tsc.')
