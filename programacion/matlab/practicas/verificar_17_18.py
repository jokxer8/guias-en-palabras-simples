"""Cotejo aritmético independiente; no ejecuta MATLAB."""
def area(t,v):
    return sum((b-a)*(x+y)/2 for a,b,x,y in zip(t,t[1:],v,v[1:]))
def select(v,lo=2,hi=4):return [n for n in v if lo<=n<=hi]
assert area([0,2,5],[2,4,2])==15
assert area([0,2,4],[2,4,2])==12
assert area([0,1,2],[2,4,2])==6
assert [n for n in [2,4,2] if n>=3]==[4]
assert select([1,4,3,0,5])==[4,3]
assert select([1,4,2,0,5])==[4,2]
assert [n for n in [1,4,2,0,5] if 2<n<=4]==[4]
assert select([2,1,4,3,5])==[2,4,3]
assert area([0,1,4],[1,5,1])==area([0,2,4],[1,5,1])==12
assert area([0,1,4],[1,5,3])==15
assert area([0,2,4],[1,5,3])==14
assert area([0,3],[2,4])==9
def group(rows,k):
    ns=[n for g,n in rows if g==k]
    return sum(ns),len(ns)
rows=[('A',2),('B',0),('A',5),('B',4),('A',1)]
assert group(rows,'A')==(8,3)
assert group(rows,'B')==(4,2)
assert group(rows+[('B',0)],'B')==(4,3)
assert group(rows+[('A',0)],'A')==(8,4)
def residual(a,b):return [n-m for n,m in zip(b,a)]
assert residual([5,9,6],[4,11,6])==[-1,2,0]
assert residual([5,9,6],[4,10,6])==[-1,1,0]
assert not all(abs(n)<=1 for n in [-1,2,0])
assert all(abs(n)<=1 for n in [-1,1,0])
assert [all(abs(n)<=2 for n in residual([4,7,9],v)) for v in [[2,8,9],[1,8,9],[6,9,7]]]==[True,False,True]
assert all(n<=2 for n in residual([4,7,9],[1,8,9]))
assert not all(abs(n)<=2 for n in residual([4,7],[4,10]))
def ax(x):return [2*x[0]+x[1],x[0]+x[1]]
assert ax([3,1])==[7,4]
assert ax([2,2])==[6,4]
assert ax([3,2])==[8,5]
assert ax([3,3])==[9,6]
assert [area([0,1,3],[2,4,n]) for n in [6,5,4,7]]==[13,12,11,14]
assert [any(x>5 for x in [2,4,n]) for n in [6,5,4,7]]==[True,False,False,True]
assert any(x>=5 for x in [2,4,5])
assert [area([0,1,2],[2,4,n]) for n in [6,5,4]]==[8,7.5,7]
assert area([0,2,3],[2,6,0])==11
assert area([0,2,5],[1,3,5])==16
assert area([0,2,5],[1,3,6])==17.5
print('34 aserciones de modelo aritmético; no MATLAB.')
