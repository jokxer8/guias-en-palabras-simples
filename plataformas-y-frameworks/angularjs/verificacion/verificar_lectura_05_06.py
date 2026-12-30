"""Contrastes acotados; no AngularJS, Angular, HTML de navegador ni red."""
from pathlib import Path
import re, subprocess, tempfile, json, xml.etree.ElementTree as ET

root=Path(__file__).resolve().parents[1]
a=(root/'capitulos/05-clases-estilos-opciones-y-plantillas.md').read_text()
b=(root/'capitulos/06-directivas-personalizadas-y-ngmodelcontroller.md').read_text()
c=(root/'practicas/EVALUACIONES-ACUMULATIVAS.md').read_text().split('<a id="modulo-2"></a>',1)[1]
blocks=[fragment for text in (a,b,c) for fragment in re.findall(r'~~~javascript\n(.*?)\n~~~',text,re.S)]
assert len(blocks)==4
count=0
def test(got,want):
    global count
    assert got==want,(got,want)
    count+=1
# JS literal with inert registry; invokes only author functions.
with tempfile.TemporaryDirectory() as d:
    for i,block in enumerate(blocks):
        path=Path(d)/f'fragment-{i}.js'
        path.write_text(block)
        subprocess.run(['node','--check',str(path)],check=True)
        prefix="""
var found={};
var app={controller:(n,f)=>found.controller=f,component:(n,v)=>found.component=v,directive:(n,f)=>{found.name=n;found.directive=f();}};
var angular={module:()=>app};
"""
        suffix="""
var output={};
if(found.controller){output.instance=new found.controller();}
if(found.component){output.alias=found.component.controllerAs;output.first=new found.component.controller();output.second=new found.component.controller();output.first.codigo='S2';}
if(found.directive){
  let m={$parsers:[],$formatters:[]};
  found.directive.link(null,null,null,m);
  output.contract=[found.name,found.directive.restrict,found.directive.require];
  output.parsers=m.$parsers.map(f=>['b7','c9',75].map(x=>f(x)));
  output.formatters=m.$formatters.map(f=>['b7','c9',75].map(x=>f(x)));
}
console.log(JSON.stringify(output));
"""
        def run(code):
            path.write_text(prefix+code+suffix)
            return json.loads(subprocess.check_output(['node',str(path)],text=True))
        r=run(block)
        if i==0:
            test(r['instance'],{'activa':False,'tamano':'18px','codigos':['T1','T2'],'elegida':'T1'})
        else:
            test(r['contract'],['notaMayus' if i==3 else 'codigoMayus','A','ngModel'])
            parser=i==1
            test(r['parsers'],[['B7','C9',75]] if parser else [])
            test(r['formatters'],[] if parser else [['B7','C9',75]])
            mutant=block.replace('$parsers','$formatters') if parser else block.replace('$formatters','$parsers')
            m=run(mutant)
            test(m['parsers'],[] if parser else [['B7','C9',75]])
            test(m['formatters'],[['B7','C9',75]] if parser else [])
            test(run(block),r)
            if i==3:
                test(r['alias'],'ficha')
                test(r['first']['codigo'],'S2')
                test(r['second']['codigo'],'S1')
# Acotación conceptual: solo las reglas y datos de los retos.
html=re.findall(r'~~~html\n(.*?)\n~~~',a,re.S)
test(len(html),2)
test("ng-class=" in html[0] and "ng-style=" in html[0],True)
test('ng-model="panel.elegida"' in html[0],True)
test("ng-options=" in html[0] and 'id="ficha.html"' in html[0],True)
def visual(conditional, state, size):
    return (state if conditional else True, state if not conditional else False, size)
for activa,size,expected in [(False,'16px',(True,False,'16px')),(True,'16px',(True,True,'16px')),(True,'20px',(True,True,'20px'))]:
    test(visual(False,activa,size),expected)
    test(visual(True,activa,size)[0],activa)
for choice in ('M1','M2'):
    original={'elegida':'M1','nota':'Revisar'}
    repaired=original.copy()
    original['nota']=choice
    repaired['elegida']=choice
    test((original['elegida'],original['nota']),('M1',choice))
    test((repaired['elegida'],repaired['nota']),(choice,'Revisar'))
templates={'resumen.html':'Resumen','detalle.html':'{{panel.nota}}'}
test('id="detalle.html"' in html[1],True)
for note,active in [('Patio',False),('Aula',True)]:
    test((templates['resumen.html'],active),('Resumen',active))
    test((templates['detalle.html'].replace('{{panel.nota}}',note),active),(note,active))
test('ausente.html' in templates,False)
eval_html=re.findall(r'~~~html\n(.*?)\n~~~',c,re.S)[0]
test('ng-click="ficha.activa = true"' in eval_html,True)
test('ng-model="ficha.nota"' in eval_html,True)
def clicks(initial, toggle):
    states=[initial]
    for _ in range(2):
        states.append(not states[-1] if toggle else True)
    return states
test(clicks(False,False),[False,True,True])
test(clicks(False,True),[False,True,False])
test(clicks(True,False),[True,True,True])
test(clicks(True,True),[True,False,True])
def choose(field,choice):
    values={'codigo':'S1','nota':'Conservar'}
    values[field]=choice
    return values['codigo'],values['nota']
for choice,original,fixed in [('S1',('S1','S1'),('S1','Conservar')),('S2',('S1','S2'),('S2','Conservar'))]:
    test(choose('nota',choice),original)
    test(choose('codigo',choice),fixed)
for n in ('05','06'):
    tree=ET.parse(root/f'assets/mapa-{n}.svg')
    test(tree.getroot().tag,'{http://www.w3.org/2000/svg}svg')
print(f'{count} contrastes acotados; {len(blocks)} bloques literales Node --check y funciones con registro inerte; no AngularJS ni DOM.')
