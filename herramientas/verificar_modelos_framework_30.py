from collections import Counter
checks=Counter()
def check(cat, actual, expected):
 assert actual==expected,(cat,actual,expected)
 checks[cat]+=1
def progress(n, fault=None):
 done=0
 for i in range(n):
  if i==fault: return done,'fallo'
  done+=1
 return done,'éxito' if n else 'sin filas'
for n,f,e in [(3,2,(2,'fallo')),(4,3,(3,'fallo')),(0,None,(0,'sin filas')),(5,None,(5,'éxito')),(5,2,(2,'fallo')),(5,0,(0,'fallo')),(4,2,(2,'fallo'))]:
 check('Framework 13',progress(n,f),e)
check('Framework 13',progress(4,3)!=(4,'fallo'),True)
def http(code,body):
 if code is None: return 'transporte'
 if not 200<=code<300: return 'HTTP error'
 return 'aviso' if body else 'sin aviso'
for code,body,exp in [(200,'A','aviso'),(204,'','sin aviso'),(404,'B','HTTP error'),(None,'','transporte'),(199,'X','HTTP error'),(200,'X','aviso'),(299,'X','aviso'),(300,'X','HTTP error'),(500,'X','HTTP error'),(200,'','sin aviso')]:
 check('Framework 14',http(code,body),exp)
for code in (200,300,404):
 check('Framework 14 mutante',http(code,'X')==('aviso' if code>200 else 'HTTP error'),False)
def ids(stocks,m,strict=False):
 return [k for k,v in stocks.items() if (v>m if strict else v>=m)]
for stocks,m,strict,expected in [
 ({'A':4,'B':5,'C':8,'D':0},5,False,['B','C']),({'A':4,'B':5,'C':8,'D':0},5,True,['C']),
 ({'A':4,'B':5,'C':8,'D':0},9,False,[]),({1:0,2:3,3:4,4:7},4,False,[3,4]),({1:0,2:3,3:4,4:7},4,True,[4]),({1:0,2:3,3:4,4:7},8,False,[]),
 ({11:1,12:2,13:9},2,False,[12,13]),({11:1,12:2,13:9},10,False,[]),({'P1':1,'P2':3,'P3':5},3,False,['P2','P3']),({'P1':1,'P2':3,'P3':5},3,True,['P3']),({'P1':1,'P2':3,'P3':5},6,False,[])]:
 check('EF6 13',ids(stocks,m,strict),expected)
parents=[1,2,3]; children=[1,1,3]
check('EF6 13',[children.count(p) for p in parents],[2,0,1])
check('EF6 13',[p for p in parents if p in children]!=parents,True)
check('EF6 13',1+len(parents),4)
check('EF6 13',len(set(['Norte','Sur','Norte']))!=len(parents),True)
def valid(s):return s is not None and len(s)<=4
for s,v in [(None,False),('AB12',True),('AB123',False),('X',True)]:
 check('EF6 14',valid(s),v)
check('EF6 14 mutante',valid('AB12') != (len('AB12')<4),True)
row={21:'Río',22:'Río',23:'Mar'}; row[22]='Sol'
check('EF6 14',row,{21:'Río',22:'Sol',23:'Mar'})
db={31,32}; staged=db|{33}
check('EF6 14',db,{31,32}); check('EF6 14',staged,{31,32,33}); check('EF6 14',db!=staged,True)
print(dict(checks),'total',sum(checks.values()))
