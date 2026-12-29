# Comprobación de diseño, no ejecuta MongoDB ni Oracle.
from pathlib import Path
import ast,re
n=0
def check(x):
 global n
 assert x
 n+=1
# Driver independent model, not PyMongo
def classify(doc,error=False):
 return 'error' if error else 'ausente' if doc is None else doc['unidades']
def wrong(doc,error=False): return 0 if doc is None or error else doc['unidades']
cases=[({'unidades':0},False,0),({'unidades':7},False,7),(None,False,'ausente'),(None,True,'error')]
for d,e,out in cases: check(classify(d,e)==out)
check(wrong(None)==0 and classify(None)=='ausente')
check(wrong(None,True)==0 and classify(None,True)=='error')
for d,e,out in cases: check(classify(d,e)==out)
# conceptual majority and shard key
for votes,want in [(2,True),(1,False),(3,True)]: check((votes>3//2)==want)
check((1>0)!=False)
for k,want in [(99,'X'),(100,'Y'),(101,'Y'),(20,'X')]: check(('X' if k<100 else 'Y')==want)
check(('Y' if 101==100 else 'X')!='Y')
print(n, 'comprobaciones de diseño')
p=next((Path(__file__).resolve().parents[1]/'capitulos').glob('11-*.md'))
for b in re.findall(r'```python\n(.*?)```',p.read_text(),re.S):
 ast.parse(b)
print('Bloque Python literal: AST válido; no ejecución de PyMongo')
