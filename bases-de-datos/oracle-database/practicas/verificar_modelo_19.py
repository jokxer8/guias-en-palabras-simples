"""Contraprueba de diseño, no ejecuta Oracle ni Data Pump."""
def rows_equal(a,b):
    return sorted(a)==sorted(b)
origin=[(11,2),(12,None),(13,0),(14,4)]
a=[(11,2),(12,None),(13,0),(15,4)]
b=[(11,2),(12,0),(13,0),(14,4)]
c=origin.copy()
for candidate,expected in [(a,False),(b,False),(c,True)]:
    assert rows_equal(origin,candidate)==expected
# Un mutante que solo cuenta y suma aprueba incorrectamente a y b.
assert all(len(x)==len(origin) and sum(v or 0 for _,v in x)==6 for x in [origin,a,b])
assert not rows_equal([(12,0)],[(12,None)])
policy=[True,False,False,True,True,False]
observed=[True,False,True,True,False,False]
assert [i for i,(p,x) in enumerate(zip(policy,observed)) if p!=x]==[2,4]
assert not all(p==x for p,x in zip(policy,observed))
assert policy==policy.copy()
def accept(rows,index,key,log,read,write_denied):
    return all([rows,index,key,log,read,write_denied])
assert not accept(True,True,False,True,True,False)
assert not accept(True,True,True,False,False,False)
assert accept(True,True,True,True,True,True)
assert not accept(True,True,True,True,True,False)
assert not accept(True,True,True,True,False,True)
assert not rows_equal([(30,4),(31,0),(32,None)],[(30,4),(31,0),(32,None),(33,6)])
print("14 aserciones de diseño correctas; Oracle no ejecutado")
