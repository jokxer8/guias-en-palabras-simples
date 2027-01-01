"""Modelo independiente de los datos de los retos; no ejecuta Framework, SQL ni ZIP."""
from decimal import Decimal
from datetime import date

fichas = [('C#', '4.8'), ('C#', '8'), ('VB', '4.8')]
assert [d == '4.8' for _, d in fichas] == [True, False, True]
assert [l == 'C#' for l, _ in fichas] != [True, False, True]

def fase(compila, excepcion, salida, prevista):
    if not compila:
        return 'compilación'
    if excepcion:
        return 'ejecución'
    return 'correcto' if salida == prevista else 'lógica'
assert [fase(False,False,None,12), fase(True,True,None,12),
        fase(True,False,11,12), fase(True,False,10,10)] == [
        'compilación','ejecución','lógica','correcto']
assert fase(True,False,11,12) != 'correcto'

def ficha(texto, fecha, precio):
    punto = format(Decimal(precio), '.2f')
    return texto.strip(), fecha.isoformat(), punto.replace('.', ','), punto
assert ficha('  Kit escolar  ',date(2027,1,4),'15.25') == ('Kit escolar','2027-01-04','15,25','15.25')
assert ficha('  Kit  básico  ',date(2027,1,4),'0') == ('Kit  básico','2027-01-04','0,00','0.00')
assert '  Kit  básico  '.replace(' ','') != 'Kit  básico'
assert ficha('  Caja, azul  ',date(2027,2,7),'2.50') == ('Caja, azul','2027-02-07','2,50','2.50')

filas = [(9,5),(3,7),(2,5),(4,3),(6,8)]
def informe(umbral):
    return [i for i,c in sorted((f for f in filas if f[1]>=umbral),key=lambda f:(f[1],f[0]))]
assert informe(5)==[2,9,3,6]
assert informe(9)==[]
assert informe(7)==[3,6]
assert [i for i,c in sorted((f for f in filas if f[1]>5),key=lambda f:(f[1],f[0]))]!=informe(5)
assert [i for i,c in sorted((f for f in filas if f[1]>=5),key=lambda f:f[1])]!=informe(5)
assert [i for i,c in filas]==[9,3,2,4,6]

origen={'A.txt':'Lápiz: 4','B.txt':'Papel: 7'}
copia={'A.txt':'Lápiz: 4','B.txt':'Papel: 0'}
assert set(origen)==set(copia)
assert origen!=copia
assert [origen[k]==copia[k] for k in origen]==[True,False]
assert origen=={'A.txt':'Lápiz: 4','B.txt':'Papel: 7'}
assert origen!={'A.txt':'Lápiz: 3','B.txt':'Papel: 7'}

a={'P':4,'Z':0}; b={'P':7,'Z':0}
def total(fuente,codigo,cantidad):
    if cantidad<0 or codigo not in fuente:
        return None
    return cantidad*fuente[codigo]
assert total(a,'P',3)==12
assert total(b,'P',3)==21
assert total(a,'Z',3)==0
assert total(a,'X',3) is None
assert total(a,'P',0)==0
assert total(a,'P',-1) is None
assert total(a,'Q',0) is None
assert a.get('X',0)*3==0 and total(a,'X',3) is None  # mutante con ausencia como cero
assert 3*4!=total(b,'P',3)  # mutante de precio fijo
print('28 sentencias assert: modelos independientes de plataforma, diagnóstico, formatos, filtros, recuperación y proveedores; no ejecución .NET Framework.')
