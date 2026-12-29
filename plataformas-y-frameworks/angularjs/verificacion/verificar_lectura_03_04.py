"""Contrastes de lectura, no AngularJS ni DOM real; casos del texto literal."""
from pathlib import Path
import re
import subprocess
import json
root = Path(__file__).resolve().parents[1]
c3 = (root / "capitulos/03-reconoce-componentes-y-sus-alias.md").read_text()
c4 = (root / "capitulos/04-lee-directivas-de-presentacion-e-interaccion.md").read_text()
js = re.findall(r"~~~javascript\n(.*?)\n~~~", c3 + "\n" + c4, re.S)
assert len(js) == 5
# Modela el registro mediante un objeto inerte. Node comprueba sintaxis y llama
# únicamente las funciones de JavaScript de los ejemplos, sin cargar AngularJS.
stub = """
var registros={};
var angular={module:()=>({controller:(n,f)=>registros[n]={controller:f},
  component:(n,o)=>registros[n]=o})};
"""
def read(i):
    subprocess.run(["node", "--check", "-"], input=js[i], text=True, check=True)
    code=stub+js[i]+"""
var n=Object.keys(registros)[0], r=registros[n];
var a=new r.controller(), b=new r.controller();
var k=Object.keys(a)[0]; a[k]="MUTADO";
console.log(JSON.stringify({name:n,alias:r.controllerAs||"$ctrl",
  template:r.template||null, changed:a, original:b}));
"""
    return json.loads(subprocess.check_output(["node","-"],input=code,text=True))
actual=[read(i) for i in range(len(js))]
checks=[]
def check(value):
    checks.append(bool(value)); assert value
check(actual[0]["name"]=="AvisoCtrl")
check(actual[0]["original"]["texto"]=="Abierto")
check(actual[0]["changed"]["texto"]=="MUTADO")
check(actual[1]["name"]=="avisoTurno")
check(actual[1]["alias"]=="$ctrl")
check(actual[1]["template"]=="<p>{{$ctrl.texto}}</p>")
check(actual[1]["original"]["texto"]=="Abierto")
check(actual[1]["changed"]["texto"]=="MUTADO")
check(actual[2]["name"]=="fichaPatio")
check(actual[2]["alias"]=="$ctrl" and actual[2]["template"]=="<p>{{ficha.color}}</p>")
# Defecto del alias y restauración de coincidencia.
def matches(alias, template): return "{{"+alias+"." in template
check(not matches(actual[2]["alias"], actual[2]["template"]))
check(matches("ficha", actual[2]["template"]))
check(actual[3]["original"]=={"visible":False,"piezas":["A","B"],"nota":"Revisar"})
check('ng-click="panel.visible = !panel.visible"' in c4)
check('ng-if="panel.visible"' in c4)
check('ng-repeat="pieza in panel.piezas"' in c4)
check('ng-model="panel.nota"' in c4)
def trace(start, toggle):
    return [start,toggle(start),toggle(toggle(start))]
check(trace(True,lambda x:not x)==[True,False,True])
check(trace(True,lambda x:False)!=[True,False,True])
check(trace(False,lambda x:not x)==[False,True,False])
check(trace(False,lambda x:False)!=[False,True,False])
check(trace(True,lambda x:not x)==[True,False,True])
check(actual[4]["original"]=={"titulo":"Inicial","nota":"Pendiente"})
check('ng-model="editor.nota"' in c4)
for value in ("Nuevo","Final"):
    original=actual[4]["original"].copy(); original["nota"]=value
    fixed=actual[4]["original"].copy(); fixed["titulo"]=value
    check(original["titulo"]=="Inicial" and original["nota"]==value)
    check(fixed["titulo"]==value and fixed["nota"]=="Pendiente")
    check(original!=fixed)
# Separación de condición y cardinalidad: no se infiere una de la otra.
for visible, items in [(True,["R1","R2"]),(False,["R3"]),(True,[])]:
    check((visible,len(items)) == ((True,2) if items==["R1","R2"] else (False,1) if items==["R3"] else (True,0)))
print(f"{len(checks)} contrastes acotados; {len(js)} fragmentos JS con Node (registro inerte), NO AngularJS.")
