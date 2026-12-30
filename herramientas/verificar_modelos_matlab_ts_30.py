from pathlib import Path
from collections import defaultdict
import csv, io, re, subprocess, tempfile
root=Path(__file__).resolve().parents[1]/'programacion'
counts={'matlab':0,'typescript':0}
def ck(k,a,b):
 assert a==b,(a,b)
 counts[k]+=1
def groups(rows):
 text='Sala,Cantidad\n'+'\n'.join(f'{k},{v}' for k,v in rows)
 with tempfile.NamedTemporaryFile(mode='w+',suffix='.csv') as f:
  f.write(text); f.flush(); f.seek(0)
  d=defaultdict(list)
  for r in csv.DictReader(f): d[r['Sala']].append(int(r['Cantidad']))
 return {k:(sum(v),len(v)) for k,v in d.items()}
for rows, expected in [
 ([('A',2),('B',7),('A',4)],{'A':(6,2),'B':(7,1)}),
 ([('A',2),('B',7),('A',0)],{'A':(2,2),'B':(7,1)}),
 ([('C',3),('D',8),('C',5)],{'C':(8,2),'D':(8,1)}),
 ([('C',3),('D',8),('C',0)],{'C':(3,2),'D':(8,1)}),
 ([('P',0),('Q',6),('P',9),('Q',2)],{'P':(9,2),'Q':(8,2)}),
 ([('P',0),('Q',6),('P',3),('Q',2)],{'P':(3,2),'Q':(8,2)}),
 ([('P',0),('Q',6),('P',1),('Q',2)],{'P':(1,2),'Q':(8,2)}),
 ([('R',2),('R',8),('S',6),('R',5),('S',4),('S',2)],{'R':(15,3),'S':(12,3)}),
 ([('R',2),('R',8),('S',6),('R',5),('S',4),('S',2),('R',0)],{'R':(15,4),'S':(12,3)}),
 ([('A',5),('B',9),('A',1)],{'A':(6,2),'B':(9,1)}),
 ([('L',4),('L',0),('M',4)],{'L':(4,2),'M':(4,1)}),
 ([('Z',2),('Z',6),('Z',10)],{'Z':(18,3)})]:
 ck('matlab',groups(rows),expected)
ck('matlab',(6+3)/2,4.5)
ck('matlab',12/3,4)
ck('matlab',15/4,3.75)
ck('matlab',10/3,(6+4+0)/3)
# immutable Python model of value class, not MATLAB execution
def agregar(obj,n): return (obj[0]+n,)
for a,b,x,y,expected in [(4,10,3,0,(7,10)),(11,2,0,5,(11,7)),(3,7,2,4,(5,11)),(5,11,0,1,(5,12)),(5,11,0,2,(5,13)),(2,9,6,1,(8,10)),(2,9,0,3,(2,12)),(1,9,4,0,(5,9)),(5,3,1,7,(6,10))]:
 aa,bb=agregar((a,),x),agregar((b,),y)
 ck('matlab',(aa[0],bb[0]),expected)
orig=(6,); agregar(orig,2); ck('matlab',orig,(6,))
ck('matlab',agregar(orig,2),(8,))
ck('matlab',5+12,17)
# execute TS literal with erased types in Node; shim is not browser
def block(n):
 p=next((root/'typescript/capitulos').glob(f'{n}-*.md'))
 return re.search(r'~~~typescript\n(.*?)\n~~~',p.read_text(),re.S).group(1)
web=block(13); mix=block(14)
def run(s):
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/'sample.ts';p.write_text(s)
  return subprocess.check_output(['node',str(p)],text=True).strip().splitlines()
def dom(s,exists=True,actualid='salida'):
 pre=f'const el = {{textContent: "SIN CAMBIO"}}; const document={{getElementById:(id:string) => ({str(exists).lower()} && id === "{actualid}") ? el : null}};\n'
 return run(pre+s+'\nconsole.log(el.textContent);')
for a,b,exists,id,expected in [(10,6,True,'salida','4'),(10,10,True,'salida','0'),(10,6,False,'salida','SIN CAMBIO'),(15,8,True,'salida','7'),(8,8,True,'salida','0'),(12,3,True,'cupo','SIN CAMBIO'),(7,2,True,'salida','5'),(2,2,True,'salida','0'),(4,1,True,'salida','3'),(9,4,True,'salida','5'),(5,5,False,'salida','SIN CAMBIO'),(11,3,True,'total','SIN CAMBIO')]:
 ck('typescript',dom(web.replace('libres(10, 6)',f'libres({a}, {b})'),exists,id),[expected])
ck('typescript',dom(web.replace('libres(10, 6)','libres(12, 3)').replace('"salida"','"cupo"'),True,'cupo'),['9'])
ck('typescript',dom(web.replace('capacidad - ocupadas','capacidad + ocupadas')),['16'])
ck('typescript',dom(web),['4'])
ck('typescript',run(mix),['4','9','Pendientes: 9'])
ck('typescript',run(mix.replace('ConEtiqueta(9)','ConEtiqueta(0)')),['4','0','Pendientes: 0'])
ck('typescript',run(mix.replace('String(this.total())','"9"').replace('ConEtiqueta(9)','ConEtiqueta(0)')),['4','0','Pendientes: 9'])
ck('typescript',run(mix),['4','9','Pendientes: 9'])
base=mix.split('const a = new Ficha')[0]
for prefix,a,b,c in [('Pendientes',12,3,0),('Libros',2,2,8),('Tareas',1,0,4),('Pendientes',1,7,2)]:
 s=base.replace('Pendientes: ',prefix+': ')+f'\nconst a = new Ficha({a}); const b = new ConEtiqueta({b}); const c = new ConEtiqueta({c}); console.log(a.total()); console.log(b.total()); console.log(c.total()); console.log(b.etiqueta()); console.log(c.etiqueta());'
 ck('typescript',run(s),[str(a),str(b),str(c),f'{prefix}: {b}',f'{prefix}: {c}'])
for i in (0,5,8,1):
 ck('typescript',(i,i*2),(i,2*i))
print(counts)
