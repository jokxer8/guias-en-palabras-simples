# Comprobación de diseño, no ejecuta MongoDB ni Oracle.
from pathlib import Path
import ast,re
n=0
def check(x):
 global n
 assert x
 n+=1
# SQL logic model, not Oracle
rows=[(8,0),(6,3),(7,1)]
def select(rows, threshold): return sorted(k for k,v in rows if v>=threshold)
check(select(rows,1)==[6,7]);check(sorted(k for k,v in rows if v>1)==[6])
check(select(rows,1)==[6,7])
ids=[9,4,5,2]
check(sorted(x for x in ids if x>=4)==[4,5,9]);check(not [x for x in ids if x>15])
check(len([x for x in ids if x>15])==0)
def cardinality(values):
 return 'ausente' if not values else 'ambiguo' if len(values)>1 else values[0]
for v,out in [([0],0),([5],5),([7,8],'ambiguo'),([],'ausente')]: check(cardinality(v)==out)
check((0 if not [] else None)!=cardinality([]))
check((0 if len([7,8])!=1 else 7)!=cardinality([7,8]))
for v,out in [([0],0),([5],5),([7,8],'ambiguo'),([],'ausente')]: check(cardinality(v)==out)
check(sum(x for x in [2,4,7,4] if x>=4)==15)
check(sum(x for x in [2,4,7,4] if x==4)==8)
check(sum(x for x in [2,4,7,4] if x>=4)==15)
print(n, 'comprobaciones de diseño; no motor Oracle')
