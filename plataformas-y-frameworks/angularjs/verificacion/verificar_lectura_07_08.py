"""Contrastes de diseño y funciones JavaScript aisladas; no AngularJS ni navegador."""
from pathlib import Path
import json, re, subprocess, tempfile, xml.etree.ElementTree as ET

root=Path(__file__).resolve().parents[1]
docs=[(root/'capitulos'/name).read_text() for name in ('07-filtros-y-funciones-auxiliares.md','08-scope-digest-watch-enlaces-y-eventos.md')]
blocks=[[x for x in re.findall(r'~~~javascript\n(.*?)\n~~~',doc,re.S)] for doc in docs]
assert list(map(len,blocks))==[2,1]
count=0
def test(got,want):
    global count
    assert got==want,(got,want)
    count+=1
prefix="""
var reg={controllers:{},filters:{}};
var app={controller:(n,f)=>reg.controllers[n]=f,filter:(n,f)=>reg.filters[n]=f()};
var angular={module:()=>app};
"""
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'fragment.js'
    for group in blocks:
        for b in group:
            p.write_text(b)
            subprocess.run(['node','--check',str(p)],check=True)
    def run(b,suffix):
        p.write_text(prefix+b+'\n'+suffix)
        return json.loads(subprocess.check_output(['node',str(p)],text=True))
    suf="""
var f=reg.filters.etiqueta;
var panel=new reg.controllers.PanelCtrl();
var out=[f(panel.codigo,'ID:'),f('x5','REF:'),f(17,'REF:'),panel.codigo,panel.codigos];
console.log(JSON.stringify(out));
"""
    b=blocks[0][0]
    expected=['ID:p3','REF:x5',17,'p3',['Sol','sur','asol']]
    test(run(b,suf),expected)
    test(run(b.replace('prefijo + codigo','codigo + prefijo'),suf),['p3ID:','x5REF:',17,'p3',['Sol','sur','asol']])
    test(run(b,suf),expected)
    b=blocks[0][1]
    suf="""var f=reg.filters.rotulo;console.log(JSON.stringify(['x5','z2',17].map(v=>f(v,'REF:'))));"""
    test(run(b,suf),['x5REF:','z2REF:',17])
    fixed=b.replace('valor + marca','marca + valor')
    test(run(fixed,suf),['REF:x5','REF:z2',17])
    test(run(b,suf),['x5REF:','z2REF:',17])
    # This inert object records the literal callbacks and explicit emissions.
    # It does not implement digest, inheritance or event propagation.
    b=blocks[1][0]
    suf="""
var watches=[], listeners=[], emitted=[];
var parent={$watch:(n,f)=>watches.push([n,f]),$on:(n,f)=>listeners.push([n,f])};
var child={$emit:(n,v)=>emitted.push([n,v])};
reg.controllers.PadreCtrl[1](parent);
reg.controllers.HijoCtrl[1](child);
var counts=[];
for(var pair of [['Listo','Listo'],['Pausa','Listo'],['Otro','Pausa']]){
 watches[0][1](pair[0],pair[1]);counts.push(parent.cambios);
}
child.notifica();
listeners[0][1]({},'R1');
console.log(JSON.stringify([parent.ficha.estado,watches[0][0],counts,emitted,listeners[0][0],parent.mensaje]));
"""
    expected=['Listo','ficha.estado',[0,1,2],[['aviso','R1']],'aviso','R1']
    test(run(b,suf),expected)
    mutant=b.replace('if (nuevo !== anterior)', 'if (true)')
    test(run(mutant,suf),['Listo','ficha.estado',[1,2,3],[['aviso','R1']],'aviso','R1'])
    test(run(b,suf),expected)
# Filter string model restricted to the ASCII examples and strict versus substring.
def select(items,needle,exact=False):
    return [x for x in items if x==needle] if exact else [x for x in items if needle.lower() in x.lower()]
for arr,query,partial,exact in [
    (['Sol','sur','asol'],'sol',['Sol','asol'],[]),
    (['Sol','asol','sol','mar'],'sol',['Sol','asol','sol'],['sol']),
    (['Marea','mar','sol'],'mar',['Marea','mar'],['mar']),
    (['Norte','prenorte','norte'],'norte',['Norte','prenorte','norte'],['norte'])]:
    old=arr.copy()
    test(select(arr,query),partial);test(select(arr,query,True),exact);test(arr,old)
for s,up,low in [('m7','M7','m7'),('N8','N8','n8'),('R4','R4','r4'),('T9','T9','t9')]:
    test((s.upper(),s.lower(),s),(up,low,s))
# Explicit model of property inheritance; no AngularJS scopes.
parent={'titulo':'Caja','ficha':{'zona':'Norte'}}
child={}
val=lambda k:child[k] if k in child else parent[k]
child['titulo']='Mostrador'
test((parent['titulo'],val('titulo')),('Caja','Mostrador'))
child={}
val('ficha')['zona']='Sur'
test((parent['ficha']['zona'],val('ficha')['zona']),('Sur','Sur'))
parent['ficha']={'zona':'Norte'};child={'ficha':{'zona':'Este'}}
test((parent['ficha']['zona'],val('ficha')['zona']),('Norte','Este'))
def watch_model(values,skip_init):
    result=[];old=values[0];n=0
    for i,new in enumerate(values):
        fired=i==0 or old!=new
        if fired and (not skip_init or new!=old):n+=1
        result.append(n);old=new
    return result
test(watch_model(['M1','M2','M2','M3'],True),[0,1,1,2])
test(watch_model(['M1','M2','M2','M3'],False),[1,2,2,3])
test(watch_model(['A','B','B','C'],True),[0,1,1,2])
# Tree model, no cancellation or DOM.
parents={'R':None,'A':'R','B':'R','C':'A'}
def recipients(origin,method):
    seen=[origin]
    if method=='emit':
        while parents[seen[-1]] is not None:seen.append(parents[seen[-1]])
    else:
        for node in seen:seen.extend(x for x,p in parents.items() if p==node)
    return set(seen)
test(recipients('C','broadcast'),{'C'})
test(recipients('C','emit'),{'C','A','R'})
test(recipients('A','broadcast'),{'A','C'})
test(recipients('B','emit'),{'B','R'})
test(recipients('R','broadcast'),set(parents))
for n in (7,8):
    svg=ET.parse(root/'assets'/f'mapa-{n:02}.svg').getroot()
    test(svg.attrib.get('role'),'img')
    test(all(svg.find('{http://www.w3.org/2000/svg}'+tag) is not None for tag in ['title','desc']),True)
print(f'{count} contrastes acotados; 3 bloques JavaScript literales con node --check, 9 ejecuciones de registro inerte, no framework.')
