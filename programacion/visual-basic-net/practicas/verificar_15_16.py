"""Contrapruebas de diseño Python; no ejecuta VB.NET ni WinForms."""
def check(actual, expected):
    assert actual == expected, (actual, expected)
check([5 if n>=20 else 0 for n in (19,20,21)],[0,5,5])
check([5 if n>20 else 0 for n in (19,20,21)],[0,0,5])
check([4 if w<=3 else 7 for w in (2,3,4)],[4,4,7])
check([4 if w<3 else 7 for w in (2,3,4)],[4,7,7])
check([0<n<=4 for n in (-1,0,1,3,4,5)],[False,False,True,True,True,False])
check([n==4 for n in (-1,0,1,3,4,5)],[False,False,False,False,True,False])
check([n*2+(3 if n>=5 else 0) for n in (0,4,5,6)],[0,8,13,15])
check([n*(2+(3 if n>=5 else 0)) for n in (0,4,5,6)],[0,8,25,30])
check([5 if n>=20 else 0 for n in (19,20,21)],[0,5,5])
check(3*4,12)
check(0*4,0)
check(3+4,7)
check([n+": "+p for n,p in [('Marta','B2'),('Leo','A9')]],['Marta: B2','Leo: A9'])
check([n*6+2 if n else 0 for n in (0,1,4)],[0,8,26])
check([n*8 for n in (0,1,4)],[0,8,32])
check([12<=n<=17 for n in (11,12,15,17,18)],[False,True,True,True,False])
check([n>=12 or n<=17 for n in (11,12,15,17,18)],[True]*5)
check([2<=n<=6 for n in (1,2,4,6,7)],[False,True,True,True,False])
check([n in (2,6) for n in (1,2,4,6,7)],[False,True,False,True,False])
def progress(total,fail):
    steps=[f'0/{total}']; enabled=False
    try:
        for i in range(1,total+1):
            if i==fail: raise ValueError('Ensayo')
            steps.append(f'{i}/{total}')
        steps.append('Terminado')
    except ValueError: steps.append('Falló')
    finally: enabled=True
    return steps,enabled
check(progress(4,None),(['0/4','1/4','2/4','3/4','4/4','Terminado'],True))
check(progress(4,3),(['0/4','1/4','2/4','Falló'],True))
check(progress(3,2),(['0/3','1/3','Falló'],True))
print("22 contrastes de diseño: OK (no ejecución VB.NET)")
