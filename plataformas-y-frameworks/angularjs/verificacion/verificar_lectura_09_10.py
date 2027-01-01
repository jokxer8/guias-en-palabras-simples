"""Contraste del JS literal con registro inerte; no es AngularJS."""
from pathlib import Path
import re, subprocess, tempfile, xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
n = 0

def check(ok):
    global n
    assert ok
    n += 1

def block(num):
    path = next((ROOT/'capitulos').glob(f'{num:02}-*.md'))
    return re.search(r'~~~javascript\n(.*?)\n~~~',path.read_text(),re.S)[1]

pre = """
const assert = require('node:assert/strict');
const records = {};
const reg = {};
for (const k of ['constant','factory','service','provider','controller']) {
 reg[k] = (name,value) => { records[name]=value; };
}
reg.config = value => { records.config=value; };
const angular = {module(){return reg;}};
"""
def run(code, verify):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'test.cjs'
        p.write_text(pre+code+'\n'+verify)
        subprocess.run(['node','--check',str(p)],check=True)
        subprocess.run(['node',str(p)],check=True)
        check(True)

c9=block(9)
v9="""
const service = records.prestamos[1](records.DIAS);
let a={}, b={};
records.EntradaCtrl[2](service,a);
records.SalidaCtrl[2](service,b);
assert.equal(a.total, EXPECT_A);
assert.equal(b.total, EXPECT_B);
assert.equal(service.plazo(0),0);
assert.equal(new records.aviso().texto,'Plazo calculado');
"""
for source,a,b in [(c9,14,21),(c9.replace("'DIAS', 7","'DIAS', 4"),8,12),(c9.replace("'DIAS', 7","'DIAS', 4").replace('prestamos.plazo(2)','2 * 7'),14,12),(c9,14,21)]:
    run(source,v9.replace('EXPECT_A',str(a)).replace('EXPECT_B',str(b)))
c10=block(10)
v10="""
const provider = new records.lectura();
let adapt;
const provide={decorator(name,fn){assert.equal(name,'lectura');adapt=fn[1];}};
assert.deepEqual(records.config.slice(0,2),['lecturaProvider','$provide']);
records.config[2](provider,provide);
const service=adapt(provider.$get());
const scope={};
records.VisorCtrl[2](service,scope);
assert.equal(scope.etiqueta, EXPECT);
"""
for src,out in [(c10,'Sensor F'),(c10.replace("cambiaUnidad('F')","cambiaUnidad('R')"),'Sensor R'),(c10.replace("cambiaUnidad('F')","cambiaUnidad('R')").replace("'Sensor ' + $delegate.etiqueta","'Sensor F'"),'Sensor F'),(c10,'Sensor F'),(c10.replace("lecturaProvider.cambiaUnidad('F');",""),'Sensor C')]:
    run(src,v10.replace('EXPECT',repr(out)))
# Independent pencil-and-paper model of student exercises, not actual injection.
for factor, expected in [(6,(30,0)),(3,(15,0)),(9,(36,63)),(5,(20,35)),(2,(8,14))]:
    quantities=(5,0) if factor in (6,3) else (4,7)
    check(tuple(q*factor for q in quantities)==expected)
check(5*6 != 5*3)
check(0*6 == 0*3)
check(7*9 != 7*5)
check((1*5,7*5)==(5,35))
check(('kg','caja')!=('caja','caja'))
for z,t in [('Este','Noche'),('Oeste','Mañana')]:
    check((z,t)!=(t,z))
for category in ['Revista','Mapa','Libro']:
    check(('[Cat] '+category == '[Cat] Libro') == (category=='Libro'))
for num in (9,10):
    check(ET.parse(ROOT/f'assets/mapa-{num:02}.svg').getroot().tag.endswith('svg'))
print(f'{n} contrastes acotados; 9 ejecuciones Node de registro inerte y sintaxis. Sin AngularJS.')
