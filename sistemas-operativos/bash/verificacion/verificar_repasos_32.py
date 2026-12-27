"""Contraprueba de los repasos 3.2 de Bash con bloques literales y datos ficticios."""
from pathlib import Path
import subprocess as sp,tempfile,re,os
B=Path(__file__).resolve().parents[1]
key=(B/"RECTIFICA-REPASOS-INDIVIDUALES.md").read_text()
count=0
def check(actual,expected,desc):
 global count
 assert actual==expected,(desc,actual,expected)
 count+=1
def run(code,cwd):
 env={"PATH":os.environ.get("PATH","/usr/bin:/bin"), "TMPDIR":str(cwd), "LC_ALL":"C.UTF-8"}
 return sp.run(["bash","--noprofile","--norc","-c",code],cwd=cwd,env=env,stdout=sp.PIPE,stderr=sp.PIPE,text=True,timeout=10)
def blocks(src):return re.findall(r'(?:~~~|```)bash\n(.*?)\n(?:~~~|```)',src,re.S)
expected={
1:["Entrada A\nSalida B\n","Registro listoRegistro listo\n"],
3:["Inicio: Sala  2\nFin: Sala  2\nTurno: Tarde\nInicio: Sala Norte\nFin: Sala Norte\nTurno: Tarde\n","Rótulo: $titulo\nRótulo: Reunión general\nCopia: Reunión general_copia\n"],
5:["cable=0\npantalla=1\n","consulta terminada\ncaptura tardía=0\nUSB=1\nred=0\n"],
7:["<Sector A>\n<>\n<Sector  B>\nTotal: 3\nTotal: 0\n","<Oficina>\n<Norte>\n<Sala>\n<B>\nTotal sin comillas: 4\n<Oficina Norte>\n<Sala  B>\nTotal con comillas: 2\n"],
8:[None,"Defectuoso: 0\nDefectuoso: 0\nDefectuoso: 0\nCorregido: 0\nCorregido: 1\nCorregido: 1\n"],
11:["argumentos=2\n<Turno  A>\n<>\nargumentos=2\n<Turno>\n<A>\n","Estados de búsqueda: 0,1\nargumentos=1\n<Taller Norte>\nargumentos=1\n<>\nargumentos=1\n<Aula 3>\nargumentos=1\n<Taller>\nargumentos=1\n<Norte>\nargumentos=1\n<Aula>\nargumentos=1\n<3>\nEstado tardío: 0\n"]
}
for n,ex in expected.items():
 section=key.split(f"## Capítulo {n:02d}\n")[1].split("\n## Capítulo")[0]
 code=blocks(section); check(len(code),2,f"{n} two code blocks")
 for i,(b,want) in enumerate(zip(code,ex)):
  with tempfile.TemporaryDirectory() as td:
   r=run(b,Path(td))
   actual="\n".join(l.rsplit(" -> ",1)[1] for l in r.stdout.splitlines()) if n==8 and i==0 else r.stdout
   check((r.returncode,actual,r.stderr),(0,"0\n1\n1" if want is None else want,""),f"{n}/{i+1} literal")
def find(n,name_filter=None):
 fs=[p for p in (B/"capitulos").glob(f"{n:02}-*.md") if ((name_filter in p.name) if name_filter else not ('pistas' in p.name or 'rectifica' in p.name))]
 assert len(fs)==1,fs
 return fs[0].read_text()
def program(text):
 return next(b for b in blocks(text) if b.startswith("#!/usr/bin/env bash"))
def process(script,args,cwd):
 return sp.run(["bash",script,*args],cwd=cwd,stdout=sp.PIPE,stderr=sp.PIPE,timeout=10)
def summary(r,status,out,err,desc):
 check((r.returncode,r.stdout,r.stderr),(status,out,err),desc)
# Chapter 09 model: actual code from guide.
for first in (True,False):
 with tempfile.TemporaryDirectory() as dt:
  d=Path(dt); (d/"nota.sh").write_text(program(find(9)))
  name="acta.txt" if first else "control.txt"
  (d/name).write_bytes(b"conservar\n")
  r=process("nota.sh",[name],d)
  summary(r,1,b"",f"No se toca un destino existente: ./{name}\n".encode(),"09 occupied")
  check((d/name).read_bytes(),b"conservar\n","09 occupied contents")
  r=process("nota.sh",["dos palabras.txt"] if first else [],d)
  summary(r,2,b"",b"Uso: bash nota.sh nombre.txt (sin rutas ni espacios)\n","09 invalid")
  check((d/"dos palabras.txt").exists(),False,"09 invalid no output")
  fresh="libre.txt" if first else "salida.txt"
  summary(process("nota.sh",[fresh],d),0,b"",b"","09 fresh")
  check((d/fresh).read_bytes(),"Nota de práctica\n".encode(),"09 new content")
  if not first:
   summary(process("nota.sh",[fresh],d),1,b"",f"No se toca un destino existente: ./{fresh}\n".encode(),"09 repeat")
   check((d/fresh).read_bytes(),"Nota de práctica\n".encode(),"09 repeat content")
# 10
for first in (True,False):
 with tempfile.TemporaryDirectory() as dt:
  d=Path(dt); (d/"informe.sh").write_text(program(find(10)))
  f=d/"fichas";f.mkdir()
  data={"a b.txt":b"uno\ndos\n","vacia.txt":b""} if first else {"a.txt":b"uno\ndos","b.txt":b"uno\ndos\n"}
  for name,v in data.items():(f/name).write_bytes(v)
  if first:(f/"carpeta.txt").mkdir()
  out=b"a b.txt\t2\nvacia.txt\t0\n" if first else b"a.txt\t1\nb.txt\t2\n"
  for i in range(2):summary(process("informe.sh",["fichas"],d),0,out,b"","10 literal repeat")
  check({p.name:p.read_bytes() for p in f.iterdir() if p.is_file()},data,"10 preservation")
# 12 bridge and exact model
with tempfile.TemporaryDirectory() as dt:
 d=Path(dt);bridge=blocks(find(12))[0];r=run(bridge,d)
 check((r.returncode,r.stdout,r.stderr),(0,"Nombre: <Aula norte> Cantidad: <03>\nNombre: <Aula sur> Cantidad: <5>\n",""),"12 literal bridge")
 r=run(bridge.replace(r"Aula sur\t5","Aula sur 5"),d)
 check((r.returncode,r.stdout,r.stderr),(0,"Nombre: <Aula norte> Cantidad: <03>\n",""),"12 bridge no tab variant")
 (d/"resumen.sh").write_text(program(find(12,"rectifica")))
 data={
 "valida.tsv":(b"Mesa larga\t09\nSilla\t1",0,b"Filas: 2\nTotal: 10\n",b""),
 "invalida.tsv":(b"Mesa larga\t09\nSilla\tx\n",2,b"","Fila 2 inválida\n".encode()),
 "cero.tsv":(b"Caja roja\t0\nCaja azul\t08\n",0,b"Filas: 2\nTotal: 8\n",b""),
 "sin-tab.tsv":(b"Caja roja\t0\nCaja azul 8\n",2,b"","Fila 2 inválida\n".encode()),
 "vacia.tsv":(b"",3,b"","Lista vacía\n".encode()),
 }
 for name,(v,status,out,err) in data.items():
  (d/name).write_bytes(v)
  for i in range(2 if status==0 else 1):summary(process("resumen.sh",[name],d),status,out,err,f"12 {name}")
  check((d/name).read_bytes(),v,f"12 {name} intact")
print(count,"aserciones verificadas en Bash")
