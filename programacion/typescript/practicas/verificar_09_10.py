from pathlib import Path
import re, subprocess, tempfile, json, os
ts=Path(__file__).resolve().parents[1]
def code(p): return re.findall(r'~~~typescript\n(.*?)\n~~~',p.read_text(),re.S)
def run(s):
    with tempfile.TemporaryDirectory() as d:
      f=Path(d)/'case.ts';f.write_text(s)
      q=subprocess.run(['node','--experimental-transform-types','--disable-warning=ExperimentalWarning',str(f)],capture_output=True,text=True)
    assert q.returncode==0,q.stderr
    return q.stdout.splitlines()
p=next((ts/'capitulos').glob('09-*.md'))
s=code(p)[0]; tests=[(s,['en seguimiento','en seguimiento','cerrado','sin registro'],'estado === Estado.Entregado','estado === Estado.Recibido')]
for s2,e,bad,replace in zip(code(ts/'practicas/09-rectifica-tu-solucion.md'),[['pase','deténgase','prepare'],['pedir','esperar','esperar','sin lectura'],['paro','marcha','pausa','rechazado','rechazado','sin dato']],['luz === Luz.Rojo','nivel === Nivel.Bajo',' || dato === Modo.Pausa'],['luz === Luz.Amarillo','nivel === Nivel.Medio','']):
    tests.append((s2,e,bad,replace))
for i,(s,e,bad,replace) in enumerate(tests,1):
    assert bad in s, (i,bad)
    assert run(s)==e,(i,run(s),e)
    assert run(s.replace(bad,replace,1))!=e,i
    assert run(s)==e,i
    print('TS09 caso',i,'correcto/mutante/restaurado',e)
# TS10: equivalent CommonJS for 3 examples; exact TS snippets remove simple types and lower export/import into require; not tsc
def common(s):
    s=re.sub(r':number\b','',s)
    exports=re.findall(r'export function (\w+)',s)
    s=s.replace('export function','function')
    s=re.sub(r'import \{ (\w+) \} from "([^"]+)";',r'const { \1 } = require("\2");',s)
    return s+'\n'+'\n'.join('exports.'+e+' = '+e+';' for e in exports)
def modules(files,clients,exp,mutate=None):
    with tempfile.TemporaryDirectory() as d:
      cwd=Path(d)
      for name,src in files.items(): (cwd/(name+'.js')).write_text(common(src))
      def actual():
       results=[]
       for f in clients:
        q=subprocess.run(['node',str(cwd/(f+'.js'))],capture_output=True,text=True)
        results.append(q.stdout.splitlines() if q.returncode==0 else ['ERROR'])
       return results
      assert actual()==exp,actual()
      if mutate:
       name,old,new=mutate;p=cwd/(name+'.js');s=p.read_text();assert old in s
       p.write_text(s.replace(old,new,1));assert actual()!=exp; p.write_text(s);assert actual()==exp
      print('TS10 equivalente CommonJS correcto/mutante/restaurado',exp)
a,b,c=code(next((ts/'capitulos').glob('10-*.md')))
modules(dict(calculos=a,presupuesto=b,recibo=c),['presupuesto','recibo'],[['12'],['10']],('calculos','precio * cantidad','precio + cantidad'))
modules(dict(calculos=a.replace('precio * cantidad','precio * cantidad + 2'),presupuesto=b,recibo=c),['presupuesto','recibo'],[['14'],['12']],('recibo','total(2,5)','2*5'))
# actual snippets in backticks
s=(ts/'practicas/10-rectifica-tu-solucion.md').read_text()
parts=re.findall(r'(\w+)\.ts: \`(.*?)\`',s)
for group,clients,exp,mut in [
 (parts[:2],['prueba'],[['0','6','-4']],('medidas','n*2','Math.abs(n)*2')),
 (parts[2:5],['tienda','encargo'],[['17'],['19']],('encargo','cobrar(2,7)','2*7')),
 (parts[5:8],['lector','otro'],[['5','0'],['12']],('lector','restante }','saldo }'))]:
 modules(dict(group),clients,exp,mut)
