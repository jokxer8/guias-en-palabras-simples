from pathlib import Path
import re, subprocess, tempfile, os
root=Path(__file__).resolve().parents[1]/'capitulos'
env=os.environ.copy()
def blocks(n,kind='chapter'):
 p=next(p for p in root.glob(f'{n:02d}-*.md') if (p.name.endswith('rectifica-tu-solucion.md') if kind=='sol' else not p.name.endswith(('rectifica-tu-solucion.md','pistas.md'))))
 return re.findall(r'```bash\n(.*?)\n```',p.read_text(),re.S)
def run(s,cwd,*args):
 return subprocess.run(['bash','-c',s,'--',*args],cwd=cwd,env=env,text=True,capture_output=True)
count=0
def check(name,cond):
 global count
 assert cond,name
 count+=1
 print('OK',name)
with tempfile.TemporaryDirectory(prefix='eps31-bash-') as t:
 d=Path(t); env['TMPDIR']=t
 r=run(blocks(3)[0],d); check('03: expansión/dato literal',r.stdout=='Título: Informe de práctica\nLiteral: $titulo\n' and r.returncode==0)
 r=run(blocks(4)[0],d); check('04: filtro y conteo publicado',r.stdout=='pendiente: leer\npendiente: revisar\n2\n')
 r=run(blocks(5)[0],d); check('05: resultado 0/1 publicado',r.stdout=='Coincidencia: 0\nSin coincidencia: 1\n')
 r=run(blocks(6)[0],d); check('06: saludo y error publicado',r.stdout=='Hola, Ana María\nEstado: 0\nEstado: 2\n' and 'Falta el nombre.' in r.stderr)
 r=run(blocks(7)[0],d); check('07: 3 nombres y total publicado',r.stdout=='Revisar: <nota inicial.txt>\nRevisar: <plan.txt>\nRevisar: <cierre final.txt>\nTotal: 3\n')
 r=run(blocks(8)[0],d); check('08: clasifica regular/ausente/directorio',r.stdout.count('Archivo: ')==1 and r.stdout.count('No es archivo regular: ')==2)
 (d/'nota.sh').write_text(blocks(9)[0])
 def note(*args): return subprocess.run(['bash','nota.sh',*args],cwd=d,capture_output=True,text=True)
 r=note('nueva.txt'); check('09: crea destino libre',r.returncode==0 and (d/'nueva.txt').read_text()=='Nota de práctica\n')
 before=(d/'nueva.txt').read_bytes(); r=note('nueva.txt'); check('09: rechaza existente y preserva bytes',r.returncode==1 and (d/'nueva.txt').read_bytes()==before)
 r=note('../ajeno.txt'); check('09: nombre no permitido',r.returncode==2)
 r=note(); check('09: cero argumentos',r.returncode==2)
 (d/'informe.sh').write_text(blocks(10)[1]); f=d/'fichas';f.mkdir()
 (f/'turno norte.txt').write_text('a\nb\n');(f/'turno sur.txt').write_text('a\nb\nc\n');(f/'turno vacío.txt').write_text('');(f/'falso.txt').mkdir()
 before={p.name:p.read_bytes() for p in f.iterdir() if p.is_file()}
 r=run('bash informe.sh fichas',d); expected='turno norte.txt\t2\nturno sur.txt\t3\nturno vacío.txt\t0\n';check('M4: datos de evaluación/nombres/directorio/conteo',r.returncode==0 and r.stdout==expected)
 r2=run('bash informe.sh fichas',d);check('M4: repetible y fuentes intactas',r2.stdout==r.stdout and before=={p.name:p.read_bytes() for p in f.iterdir() if p.is_file()})
 r=run('bash informe.sh',d);check('M4: sin ruta dev. 2',r.returncode==2 and r.stdout=='')
 mutant=blocks(10)[1].replace('[[ -f $archivo && ! -L $archivo ]] || continue','[[ -e $archivo && ! -L $archivo ]] || continue')
 (d/'mutante.sh').write_text(mutant);r=run('bash mutante.sh fichas',d);check('M4: se detecta mutante -e en lugar de -f',r.returncode!=0 or r.stdout!=expected)
 r=run("printf '[%s]\\n' 'Sala Este' 'abierto' 'Turno de tarde'",d);check('M1: tres etiquetas esperadas',len(r.stdout.splitlines())==3)
 r=run("printf '[%s]\\n' Sala Este abierto Turno de tarde",d);check('M1: mutante sin comillas detectado',len(r.stdout.splitlines())!=3)
 r=run("printf '%s\\n' 'listo: cable' 'pendiente: red' 'nota: antes estaba pendiente: audio' 'pendiente: pantalla' | grep '^pendiente:' | wc -l",d);check('M2: conteo correcto',r.stdout=='2\n')
 r=run("printf '%s\\n' 'listo: cable' 'pendiente: red' 'nota: antes estaba pendiente: audio' 'pendiente: pantalla' | grep 'pendiente:' | wc -l",d);check('M2: mutante sin ancla detectado',r.stdout!='2\n')
 (d/'resumen.sh').write_text(blocks(12,'sol')[0]); p=d/'valida.tsv'; p.write_bytes(b'Caja roja\t08\nCaja azul\t2')
 before=p.read_bytes(); r=run('bash resumen.sh valida.tsv',d);check('12/13 código real publicado: 08 y último registro sin salto',r.returncode==0 and r.stdout=='Filas: 2\nTotal: 10\n')
 r2=run('bash resumen.sh valida.tsv',d);check('12/13 repetición y fuente intacta',r2.stdout==r.stdout and r2.returncode==0 and p.read_bytes()==before)
 (d/'invalida.tsv').write_bytes(b'Caja roja\t08\nFila mala\tX\n');r=run('bash resumen.sh invalida.tsv',d);check('12/13 inválida posterior: sin salida parcial',r.returncode==2 and not r.stdout and 'Fila 2 inválida' in r.stderr)
 (d/'vacia.tsv').write_bytes(b'');r=run('bash resumen.sh vacia.tsv',d);check('12 vacía',r.returncode==3 and not r.stdout and 'Lista vacía' in r.stderr)
 r=run('bash resumen.sh',d);check('12 sin args',r.returncode==2 and not r.stdout)
 src=blocks(12,'sol')[0]
 (d/'mut.sh').write_text(src.replace(' || [[ -n $linea ]]',''));r=run('bash mut.sh valida.tsv',d);check('12/13 mutante que omite última fila detectado',r.stdout!='Filas: 2\nTotal: 10\n' or r.returncode!=0)
 (d/'mut.sh').write_text(src.replace('10#$cantidad','$cantidad'));r=run('bash mut.sh valida.tsv',d);check('12/13 mutante que omite base decimal detectado',r.stdout!='Filas: 2\nTotal: 10\n' or r.returncode!=0)
 # Harness real publicado, en otro directorio desechable.
 h=d/'harness';h.mkdir();(h/'resumen.sh').write_text(src)
 r=run(blocks(13,'sol')[0],h);check('13 arnés publicado',r.stdout=='Pruebas correctas\n' and not r.stderr)
 print('TOTAL',count)
