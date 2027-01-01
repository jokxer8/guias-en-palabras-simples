"""Contrastes aislados: JS literal en entorno simulado y modelo de rutas, no Angular."""
import json
from pathlib import Path
import re
import subprocess

base = Path(__file__).resolve().parents[1]
def bloque(n):
    return re.search(r"```typescript\n(.*?)\n```", next((base / "capitulos").glob(n+"-*.md")).read_text(), re.S)[1]

medidor = re.search(r"export class Medidor \{(.*?)\n\}\n\n@Component", bloque("09"), re.S)[0].split("\n\n@Component")[0].replace("export class", "class",1)
mock = """
const mensajes = [];
const console = {log:(...args)=>mensajes.push(args.join(' '))};
const signal = n => { let valor=n; const leer=()=>valor; leer.set=v=>{valor=v}; return leer; };
const listeners = new Set();
const window = {innerWidth:800,addEventListener:(t,f)=>{if(t==='resize')listeners.add(f)},
 removeEventListener:(t,f)=>{if(t==='resize')listeners.delete(f)}};
function evento(n){window.innerWidth=n; for(const f of listeners) f();}
"""
secuencia = """
let a=new Medidor(); a.ngOnInit(); evento(640); a.ngOnDestroy(); evento(900);
let b=new Medidor(); b.ngOnInit(); evento(700); b.ngOnDestroy(); evento(500);
process.stdout.write(JSON.stringify(mensajes));
"""
esperado = ['Medición 800','Medición 640','Panel retirado','Medición 900','Medición 700','Panel retirado']
def run(code, expected):
    p = subprocess.run(["node","-e",code], check=True, capture_output=True, text=True)
    assert json.loads(p.stdout) == expected, p.stdout

run(mock+medidor+secuencia, esperado)
mutante=medidor.replace("removeEventListener('resize', this.actualizar)", "removeEventListener('resize', () => this.actualizar())")
assert mutante != medidor
run(mock+mutante+secuencia,['Medición 800','Medición 640','Panel retirado','Medición 900','Medición 900','Medición 700','Medición 700','Panel retirado','Medición 500','Medición 500'])
restaurado=mutante.replace("removeEventListener('resize', () => this.actualizar())","removeEventListener('resize', this.actualizar)")
assert restaurado == medidor
run(mock+restaurado+secuencia, esperado)

# Lista de configuración literal: sustituye referencias de clases por identificadores textuales.
config = re.search(r"const rutas: Routes = (\[.*?\]);", bloque("10"), re.S)[1]
clases = ["Entrada","Exposicion","Mapa","Horario","NoEncontrada"]
decl = "\n".join(f"const {c}={json.dumps(c)};" for c in clases)
p = subprocess.run(["node","-e",decl+"\nprocess.stdout.write(JSON.stringify("+config+"));"],check=True,capture_output=True,text=True)
rutas=json.loads(p.stdout)
# Modelo acotado a esta tabla: path completo para cada segmento, redirección relativa,
# ruta comodín global. No implementa algoritmo general de Angular ni historia/DOM.
def destino(tabla, segmentos):
    for r in tabla:
        path=r["path"]
        if path=="**":
            return ("NoEncontrada",)
        if path=="":
            if not segmentos:
                return (r["component"],)
            continue
        if segmentos and segmentos[0]==path:
            if "children" not in r:
                return (r["component"],) if len(segmentos)==1 else None
            hijos=r["children"]
            resto=segmentos[1:]
            for h in hijos:
                if h["path"]=="" and not resto and h.get("pathMatch")=="full":
                    resto=[h["redirectTo"]]
                    break
            for h in hijos:
                if resto==[h["path"]]:
                    return (r["component"],h["component"])
    return None
casos=[([],("Entrada",)),(["sala"],("Exposicion","Mapa")),(["sala","mapa"],("Exposicion","Mapa")),(["sala","horario"],("Exposicion","Horario")),(["equivocada"],("NoEncontrada",))]
for segmentos,res in casos:
    assert destino(rutas,segmentos)==res
m=[rutas[-1],*rutas[:-1]]
assert destino(m,["sala","horario"])==("NoEncontrada",)
assert destino(m,["equivocada"])==("NoEncontrada",)
m=m[1:]+m[:1]
assert m==rutas
assert destino(m,["sala","horario"])==("Exposicion","Horario")
# La presencia del outlet en el texto distingue el defecto estructural, no renderizado.
plantilla = re.search(r"template: `(<h2>Exposición.*?`)",bloque("10"),re.S)[1]
outlet="<router-outlet></router-outlet>"
assert outlet in plantilla
assert outlet not in plantilla.replace(outlet,"")
assert outlet in plantilla
# Umbral independiente: contraste de reglas, no ejecución del capítulo.
assert [n<600 for n in [599,600,601]]==[True,False,False]
assert [n<=600 for n in [599,600,601]]==[True,True,False]
assert [n<600 for n in [599,600,601]]==[True,False,False]
print("3 procesos Node clase literal (correcto, defecto, restaurado), 1 proceso de tabla literal; 15 contrastes de modelo/estructura; sin Angular.")
