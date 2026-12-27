"""Comprueba soluciones concretas 01–12 de Python en carpetas temporales.
No certifica todas las variantes ni aprendizaje. No instala dependencias.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
TOTAL=0

def solutions(n):
    p=ROOT/"programacion/python/practicas"/f"{n:02d}-rectifica-tu-solucion.md"
    return re.findall(r"~~~python\n(.*?)\n~~~",p.read_text(encoding="utf-8"),re.S)

def run(n, i, expected, inp="", files=None, error=None, after=None, mutation=None):
    global TOTAL
    code=solutions(n)[i]
    if mutation:
        old,new=mutation
        assert old in code,(n,i,old)
        code=code.replace(old,new,1)
    with tempfile.TemporaryDirectory() as folder:
        p=Path(folder)
        for name,value in (files or {}).items():
            (p/name).write_text(value,encoding="utf-8")
        (p/"reto.py").write_text(code,encoding="utf-8")
        r=subprocess.run([sys.executable,"-B","reto.py"],cwd=p,input=inp,text=True,capture_output=True,timeout=10)
        if error:
            assert r.returncode != 0 and error in r.stderr,(n,i,r)
        else:
            assert r.returncode==0 and r.stdout==expected and not r.stderr,(n,i,r,expected)
        for name,value in (after or {}).items():
            assert (p/name).read_text(encoding="utf-8")==value,(n,i,name)
        TOTAL+=1

def modular():
    global TOTAL
    codes=solutions(12)
    with tempfile.TemporaryDirectory() as folder:
        p=Path(folder)
        for name,text in zip(["materiales.py","prepara_clase.py","capacidad.py","sala_a.py","sala_b.py","reglas_pedidos.py","informe_pedidos.py"],codes):
            (p/name).write_text(text,encoding="utf-8")
        (p/"pedidos.csv").write_text("Pan,3\nVaso,mal\nTaza,-1\nLápiz\nAgua,2\n",encoding="utf-8")
        def test(name, out, error=None):
            global TOTAL
            r=subprocess.run([sys.executable,"-B",name],cwd=p,text=True,capture_output=True,timeout=10)
            if error: assert r.returncode!=0 and error in r.stderr,r
            else: assert (r.returncode,r.stdout,r.stderr)==(0,out,""),r
            TOTAL+=1
        test("materiales.py","Prueba: 6\n")
        test("prepara_clase.py","Hojas: 10\n")
        test("sala_a.py","12\n")
        test("sala_b.py","28\n")
        test("informe_pedidos.py","Total: 5\n")
        (p/"capacidad.py").write_text(codes[2].replace("* 4","* 5"),encoding="utf-8")
        test("sala_a.py","15\n")
        test("sala_b.py","35\n")
        (p/"pedidos.csv").write_text("",encoding="utf-8")
        test("informe_pedidos.py","Total: 0\n")
        (p/"pedidos.csv").unlink()
        test("informe_pedidos.py","",error="FileNotFoundError")

def main():
    run(1,0,"Bienvenido a la biblioteca\n")
    run(1,1,"Sala abierta\nRespeta el silencio\n")
    run(1,2,"Sala cerrada\n")
    run(1,2,"",error="SyntaxError",mutation=('"Sala cerrada"','Sala cerrada'))
    run(2,0,"Total de las entradas: 30 pesos\n")
    run(2,0,"Total de las entradas: 0 pesos\n",mutation=("entradas = 6","entradas = 0"))
    run(2,1,"Sillas disponibles: 25\n")
    run(2,1,"Sillas disponibles: 28\n",mutation=("retiradas = 3","retiradas = 0"))
    run(2,2,"Total: 12 pesos\n")
    run(2,2,"Total: 0 pesos\n",mutation=("articulos = 3","articulos = 0"))
    for inp,out in [("4","24"),("0","0")]:run(3,0,"Cuantos paquetes tienes? Lapices: "+out+"\n",inp+"\n")
    for inp,out in [("3\n4\n","12"),("5\n2\n","10")]:run(3,1,"Mesas: Tarjetas por mesa: Tarjetas: "+out+"\n",inp)
    run(3,2,"Bolsas: Objetos: 15\n","5\n")
    run(3,2,"","cinco\n",error="ValueError")
    for v,out in [(-1,"Debes pedir al menos una boleta."),(0,"Debes pedir al menos una boleta."),(1,"Total: 8 pesos")]:
        run(4,0,"Cuantas boletas quieres? "+out+"\n",str(v)+"\n")
    for v,out in [(4,"Sobran: 2"),(6,"Sobran: 0"),(7,"No cabe la solicitud")]:
        run(4,1,"Asientos: "+out+"\n",str(v)+"\n")
    for v,out in [(-1,"No disponible"),(0,"No disponible"),(1,"Total: 9"),(3,"Total: 27")]:
        run(4,2,"Reservas: "+out+"\n",str(v)+"\n")
    run(5,0,"Etiquetas: 6\nEtiquetas: 15\nEtiquetas: 3\nConteo terminado\n")
    run(5,0,"Conteo terminado\n",mutation=("[2, 5, 1]","[]"))
    run(5,1,"Piezas: 8\nCantidad invalida\nPiezas: 0\nPiezas: 12\nRevision terminada\n")
    run(5,2,"Libros: 15\nLibros: 0\nLibros: 10\nInforme terminado\n")
    run(5,2,"Informe terminado\n",mutation=("[3, 0, 2]","[]"))
    run(5,2,"Libros: 0\nInforme terminado\n",mutation=("[3, 0, 2]","[0]"))
    run(6,0,"Dos cajas: 12\nSiete cajas: 42\nSin cajas: 0\n")
    run(6,1,"Total: 10\nTotal: 0\nTotal: 20\nFin de pedidos\n")
    run(6,1,"Fin de pedidos\n",mutation=("[2, 0, 4]","[]"))
    run(6,2,"Con envio: 14\n")
    run(6,2,"Con envio: 2\n",mutation=("costo(4)","costo(0)"))
    run(6,2,"",error="TypeError",mutation=("return cantidad * 3","print(cantidad * 3)"))
    run(7,0,"Ana 3\nAna 2\nSol 0\nLeo sin registro\n")
    run(7,1,"2 1 1\n")
    run(7,1,"0 0 0\n",mutation=("['lunes', 'martes', 'viernes', 'lunes']","[]"))
    run(7,2,"(8, 1)\n(0, 0)\n")
    run(8,0,"Visita: miércoles\n",after={"visita.txt":"Visita: miércoles"})
    run(8,1,"Grupos: 3\nTotal: 12\n",after={"actividad.txt":"Grupos: 3\nTotal: 12"})
    run(8,1,"Grupos: 2\nTotal: 8\n",after={"actividad.txt":"Grupos: 2\nTotal: 8"},mutation=("grupos = 3","grupos = 2"))
    run(8,2,"True\nTrue\n",after={"entrega.txt":"Ruta B: acción"})
    for v,o in [("2","Lápices: 24"),("0","Necesitas al menos una caja."),("-1","Necesitas al menos una caja."),("dos","Escribe un entero.")]:
        run(9,0,"Cajas: "+o+"\n",v+"\n")
    for data,out in [(None,"Archivo ausente"),("3","Total: 6"),("-1","Cantidad negativa"),("tres","Cantidad no entera")]:
        run(9,1,out+"\n",files={} if data is None else {"pedido.txt":data})
    for v,out in [("1","True"),("5","True"),("0","Fuera del intervalo\nFalse"),("6","Fuera del intervalo\nFalse"),("uno","No es entero\nFalse")]:
        run(9,2,"Solicitudes: "+out+"\n",v+"\n")
    data="Atlas,1\nMapa,\nLibro,5\n"
    for d,o in [(data,"2 1\n"),(data+"Diccionario,3,otra\n","2 2\n"),(data+'Diccionario,3,otra\n"Historia, tomo 2",1\n',"3 2\n")]:
        run(10,0,o,files={"prestamos.csv":d},after={"prestamos.csv":d})
    for d,o in [("Pan,4\nAgua,2\n,1\nJugo,cero\nFruta,-1\nSal\n","6 4\n"),("","0 0\n")]:
        run(10,1,o,files={"comedor.csv":d},after={"comedor.csv":d})
    books='"Ciencia, nivel 1",2\nArte,0\nMapa,mal\nAtlas\nHistoria,3\n'
    run(10,2,"(1, 1, 3)\n",files={"libros.csv":books},after={"libros.csv":books})
    run(10,2,"(2, 1, 3)\n",files={"libros.csv":books+"Otro,1,x\n"})
    run(10,2,"Archivo ausente\n")
    run(11,0,"2\n")
    run(11,0,"",files={"salas.json":"[]"},after={"salas.json":"[]"},error="FileExistsError")
    for d,o in [("[1,2]","Registros: 2"),("[]","Registros: 0"),("{}","Tipo incorrecto"),("[","JSON inválido"),(None,"Archivo ausente")]:
        run(11,1,o+"\n",files={} if d is None else {"inventario.json":d})
    info=json.dumps([{"producto":"A"},{"cantidad":3},"texto",{"producto":"B"}])
    for d,o in [(info,"2 2"),("[]","0 0"),("{}","Tipo incorrecto"),("[","JSON inválido"),(None,"Archivo ausente")]:
        run(11,2,o+"\n",files={} if d is None else {"informe.json":d})
    modular()
    print(f"{TOTAL} comprobaciones de proceso correctas con Python {sys.version.split()[0]} (01–12). Variantes de error deliberado verificadas; pruebas pedagógicas pendientes.")

if __name__=="__main__":main()
