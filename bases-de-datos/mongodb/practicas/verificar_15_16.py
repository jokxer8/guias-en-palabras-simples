"""Trazas de datos ficticios, no motor MongoDB ni cliente."""
from collections import defaultdict
checks=0
def check(cond):
    global checks
    assert cond
    checks+=1
catalog={7:0,8:3,9:6,10:2}
def ids(data,n):return sorted(k for k,v in data.items() if v>=n)
for n,expected in [(3,[8,9]),(2,[8,9,10]),(7,[])]:check(ids(catalog,n)==expected)
check(sorted(k for k,v in catalog.items() if v>3)!=[8,9])
check(ids(catalog,3)==[8,9])
loans={20:('pendiente',0),21:('prestado',3),22:('pendiente',3)}
def change(data,k,state):
    out=dict(data)
    if k in out:out[k]=(state,out[k][1])
    return out
check(change(loans,22,'devuelto')=={20:('pendiente',0),21:('prestado',3),22:('devuelto',3)})
check(change(loans,99,'devuelto')==loans)
check(change(loans,20,'revisado')[20]==('revisado',0))
courses={31:'A',32:'A',33:'B'};courses[32]='C'
check([i for i,val in courses.items() if val=='A']==[31]);courses[33]='A'
check([i for i,val in courses.items() if val=='A']==[31,33])
def aggregate(rows):
    groups=defaultdict(lambda:[0,0])
    for zone,value in rows:
        groups[zone][0]+=value;groups[zone][1]+=1
    return sorted(groups.items(),key=lambda p:(-p[1][0],p[0]))
sales=[('Sur',2),('Norte',5),('Sur',3),('Norte',0),('Este',5)]
check(aggregate(sales)==[('Este',[5,1]),('Norte',[5,2]),('Sur',[5,2])])
check(aggregate([(z,v) for z,v in sales if v>0])!=aggregate(sales))
check(aggregate(sales)==[('Este',[5,1]),('Norte',[5,2]),('Sur',[5,2])])
check(aggregate(sales[:-1]+[('Este',6)])[0]==('Este',[6,1]))
check(aggregate([('Sur',4),('Norte',3),('Norte',1),('Sur',0)])==[('Norte',[4,2]),('Sur',[4,2])])
authors={'A1':'Ana','A2':'Luz'};refs={'L1':'A1','L2':'A1','L3':'A2'}
authors['A1']='Aída'
check(refs=={'L1':'A1','L2':'A1','L3':'A2'} and authors['A1']=='Aída')
authors['A2']='Luisa';check(refs['L3']=='A2' and authors['A2']=='Luisa')
def ordered(existing,items):
    result=set(existing)
    for value in items:
        if value in result:break
        result.add(value)
    return sorted(result)
check(ordered([40],[41,40,42])==[40,41])
check(ordered([40],[43,40,44])==[40,43])
check(ordered([9],[8,9,10])==[8,9])
print(f'{checks} contrastes de diseño MongoDB; motor NO ejecutado')
