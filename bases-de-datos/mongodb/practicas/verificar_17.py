"""Contrastes de diseño con datos ficticios; no usa MongoDB."""
def inventory(rows):
    return {i:(v,type(v)) for i,v in rows}
def same(a,b):
    return inventory(a)==inventory(b)
def authorized(user,db,action):
    permissions={'Lector':{'sala_lab':{'read'}},'Operador':{'sala_lab':{'read','write'}}}
    return action in permissions[user].get(db,set())
def accept(source,restored,index_ok,read_ok,write_denied):
    return same(source,restored) and index_ok and read_ok and write_denied
source=[('A',2),('B',0),('C',5)]
x=[('A',2),('B',0),('D',5)]
assert len(source)==len(x) and sum(v for _,v in source)==sum(v for _,v in x)
assert not same(source,x)
assert same(source,source[:])
assert not same(source,[('A',2),('B',0),('C','5')])
assert accept(source,source,True,True,True)
assert not accept(source,source,False,True,True)
assert not accept(source,source,True,True,False)
origin=[(21,0),(22,6),(23,2)]
a=[(21,0),(22,6),(25,2)]
b=[(21,0),(22,'6'),(23,2)]
assert len(origin)==len(a)==len(b)
assert not same(origin,a)
assert not same(origin,b)
assert same(origin,origin[:])
assert authorized('Lector','sala_lab','read')
assert not authorized('Lector','sala_lab','write')
assert not authorized('Lector','privada_lab','read')
assert authorized('Operador','sala_lab','read')
assert authorized('Operador','sala_lab','write')
assert not authorized('Operador','privada_lab','read')
cut=[(40,3),(41,0)]
later=cut+[(42,5)]
assert same(cut,cut[:])
assert not same(cut,later)
assert not accept(cut,cut,False,True,False)
assert accept(cut,cut,True,True,True)
assert not same([('P',0),('Q',7)],[('P',0),('R',7)])
print('22 aserciones de modelo; no ejecución MongoDB')
