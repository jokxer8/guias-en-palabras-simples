"""Contrapruebas de diseño Python; no ejecuta Excel, VBA ni AutoFilter."""
def check(actual,expected):
    assert actual==expected,(actual,expected)
check(3*7,21)
check(0*7,0)
check([f"{n} / {c}" for n,c in [('Nora','T7'),('Luis','P1')]],['Nora / T7','Luis / P1'])
check([n*9+4 if n else 0 for n in (0,1,3)],[0,13,31])
check([n*13 for n in (0,1,3)],[0,13,39])
check([n<=2 for n in (0,1,2,3,6)],[True,True,True,False,False])
check([n<2 for n in (0,1,2,3,6)],[True,True,False,False,False])
check([n<=2 for n in (5,2,4,0)],[False,True,False,True])
def info(rows):
    return max([i+2 for i,v in enumerate(rows) if v]+[1]),sum(bool(v) for v in rows)
check(info(['X7','','Y2']),(4,2))
check(info(['X7','Z9','Y2']),(4,3))
check(info(['M1','','','R9','T4']),(6,3))
check(info([]),(1,0))
check(info(['P2','','P3']),(4,2))
rows=[('L1','Abierto'),('L2','Cerrado'),('L3','Abierto'),('L4','Cerrado')]
check([c for c,s in rows if s=='Abierto'],['L1','L3'])
check([c for c,s in rows if s=='Cerrado'],['L2','L4'])
check([c for c,s in rows if s=='Ausente'],[])
check(len(rows),4)
def tags(codes):
    c=[v.lower() for v in codes]
    return ['Vacío' if not v else 'Repetido' if c.count(v)>1 else 'Único' for v in c]
check(tags(['A7','','B2','a7','C3','B2']),['Repetido','Vacío','Repetido','Repetido','Único','Repetido'])
check(tags(['N1','n1','','Q2']),['Repetido','Repetido','Vacío','Único'])
check(tags(['Q1','q1','','Q3','Q3']),['Repetido','Repetido','Vacío','Repetido','Repetido'])
check(['Vacío' if not v else 'Repetido' if v in ['a7','','b2','a7','c3','b2'][:i] else 'Único' for i,v in enumerate(['a7','','b2','a7','c3','b2'])],['Único','Vacío','Único','Repetido','Único','Repetido'])
print('21 contrastes de diseño: OK (no ejecución de Excel ni VBA)')
