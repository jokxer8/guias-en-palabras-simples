from pathlib import Path
import tempfile,re,subprocess,json
r=Path(__file__).resolve().parents[1] / 'capitulos'
def blocks(n,lang): return re.findall(r'~~~'+lang+r'\n(.*?)\n~~~',next(r.glob(f'{n}-*.md')).read_text(),re.S)
def run(path,expected):
 p=subprocess.run(['node','--experimental-transform-types',str(path)],capture_output=True,text=True)
 assert p.returncode==0,(p.stdout,p.stderr)
 assert p.stdout.strip().splitlines()==expected,(p.stdout,expected)
with tempfile.TemporaryDirectory() as d:
 root=Path(d)
 f=root/'main.ts'; original=blocks(11,'typescript')[0];f.write_text(original)
 run(f,['0','sin dato','10'])
 f.write_text(original.replace('n === null','!n'));run(f,['sin dato','sin dato','10'])
 f.write_text(original);run(f,['0','sin dato','10'])
 (root/'lib').mkdir();(root/'src').mkdir()
 lib=root/'lib/tiempo.js'; src=root/'src/main.ts'
 implementation=blocks(12,'javascript')[0]; consumer=blocks(12,'typescript')[1]
 lib.write_text(implementation);src.write_text(consumer)
 (root/'lib/tiempo.d.ts').write_text(blocks(12,'typescript')[0])
 run(src,['0','15'])
 lib.write_text(implementation.replace('* 5','* 4'));run(src,['0','12'])
 lib.write_text(implementation);run(src,['0','15'])
 configs=[json.loads(blocks(n,'json')[0]) for n in (11,12)]
 assert all(c['compilerOptions']['strict'] and c['compilerOptions']['noEmitOnError'] for c in configs)
 print('6 procesos literales, original/mutante/restaurado; 2 JSON analizados; no tsc')
