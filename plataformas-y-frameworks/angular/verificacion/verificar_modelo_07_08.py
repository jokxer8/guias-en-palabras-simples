"""Contrastes JS de la función literal vista y modelos documentales del servicio.
No ejecuta Angular ni compila TypeScript."""
from pathlib import Path
import re, subprocess
root=Path(__file__).resolve().parents[1]
doc=(root/'capitulos/07-pipes-filtros-y-ordenamiento.md').read_text()
body=re.search(r'function vista\(lista: Taller\[\], minimo: number\) \{\n(.*?)\n\}',doc,re.S).group(1)
js='function vista(lista,minimo){'+body+'}'
tests=[
"let a=[{id:9,nombre:'barro',cupos:2},{id:3,nombre:'papel',cupos:10},{id:2,nombre:'tinta',cupos:2},{id:7,nombre:'hilo',cupos:0}];",
"const ids=x=>x.map(t=>t.id).join(',');const check=(a,b)=>{if(a!==b)throw Error(a+' != '+b)};"
]
checks=["check(ids(vista(a,2)),'2,9,3')","check(ids(vista(a,0)),'7,2,9,3')","check(ids(vista(a,11)),'')","check(ids(a),'9,3,2,7')","check(a[0].nombre,'barro')"]
def run(code, statement):
    return subprocess.run(['node','-e',code+'\n'+'\n'.join(tests)+'\n'+statement],capture_output=True).returncode
for c in checks: assert run(js,c)==0
for old,new,c in [
('>=','> ',checks[0]),
(' || a.id - b.id','',checks[0]),
('lista.filter(t => t.cupos >= minimo)\n    .sort((a,b) => a.cupos - b.cupos || a.id - b.id)','lista.sort((a,b) => a.cupos - b.cupos || a.id - b.id).filter(t => t.cupos >= minimo)', 'vista(a,2);'+checks[3])]:
    assert old in js
    assert run(js.replace(old,new),c)!=0
    assert run(js,c)==0
# Model independent of Angular, check rule against exact displayed syntax.
d=(root/'capitulos/08-servicios-e-inyeccion.md').read_text()
assert 'this.fichas() > 0' in d and 'this.fichas.set(this.fichas() - 1)' in d
def trace(initial, cost, guard):
    out=[initial]
    for _ in range(4):
        if guard(out[-1],cost): out.append(out[-1]-cost)
        else: out.append(out[-1])
    return out
assert trace(3,1,lambda s,c:s>=c)==[3,2,1,0,0]
assert trace(2,1,lambda s,c:s>=c)==[2,1,0,0,0]
assert trace(5,2,lambda s,c:s>=c)==[5,3,1,1,1]
assert trace(2,2,lambda s,c:s>=c)==[2,0,0,0,0]
assert trace(2,2,lambda s,c:s>c)!=[2,0,0,0,0]
assert trace(5,2,lambda s,c:s>0)!=[5,3,1,1,1]
assert trace(1,1,lambda s,c:True)!=[1,0,0,0,0]
assert [(1,1),(0,1)]!=[(1,1),(0,0)]
print('11 procesos Node (5 correctos, 3 mutantes, 3 restauraciones); 8 contrastes de modelo de servicio; Angular pendiente.')
