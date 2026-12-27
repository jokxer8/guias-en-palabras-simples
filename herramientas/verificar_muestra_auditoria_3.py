"""Reproduce literalmente dos muestras adicionales de la tercera auditoría.

C++17 con G++ y TypeScript con Node que elimina anotaciones. Node no es un
compilador estático TypeScript: esta prueba no certifica diagnósticos de tsc.
Sin entornos, no declarar ejecución. Trabaja solo en directorios temporales.
"""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parents[1]


def blocks(path,language):
    pattern=r"^(?:`{3}|~{3})"+language+r"\n(.*?)\n(?:`{3}|~{3})\s*$"
    return re.findall(pattern,(ROOT/path).read_text(encoding="utf-8"),re.M|re.S)


def run(args,cwd):
    r=subprocess.run(args,cwd=cwd,text=True,capture_output=True,timeout=20)
    return r.returncode,r.stdout,r.stderr


def main():
    if not all(shutil.which(cmd) for cmd in ("node","g++","bash")):
        raise SystemExit("Pendiente: faltan node, g++ o bash; no se ejecutó.")
    chapter=Path("programacion/cpp/capitulos/01-compila-y-ejecuta-tu-primer-programa.md")
    source=blocks(chapter,"cpp")[0]
    command=blocks(chapter,"bash")[0]
    assert command=="g++ -std=c++17 -Wall -Wextra -pedantic catalogo.cpp -o catalogo && ./catalogo"
    with tempfile.TemporaryDirectory() as folder:
        base=Path(folder)
        p=base/"catalogo.cpp"
        p.write_text(source,encoding="utf-8")
        assert run(["bash","-c",command],base)==(0,"Catalogo de lecturas listo\n","")
        edited=source.replace("Catalogo de lecturas listo","Mi primer catalogo")
        assert source!=edited
        p.write_text(edited,encoding="utf-8")
        assert run(["./catalogo"],base)==(0,"Catalogo de lecturas listo\n","")
        bad=edited.replace('"Mi primer catalogo"','"Mi primer catalogo')
        assert edited!=bad
        p.write_text(bad,encoding="utf-8")
        ret,out,err=run(["bash","-c",command],base)
        assert ret!=0 and out=="" and err
        p.write_text(edited,encoding="utf-8")
        assert run(["bash","-c",command],base)==(0,"Mi primer catalogo\n","")
        print("C++ 01: cuatro comprobaciones; una compilación inválida detectada sin ejecutar el binario anterior.")

    chapter=Path("programacion/typescript/capitulos/02-variables-y-tipos-basicos.md")
    intro,calculation,bridge=blocks(chapter,"typescript")
    rectification=Path("programacion/typescript/practicas/02-rectifica-tu-solucion.md")
    difficult=next(b for b in blocks(rectification,"typescript") if "let vasos" in b)
    with tempfile.TemporaryDirectory() as folder:
        base=Path(folder)
        p=base/"prueba.ts"
        def check(code,expected):
            p.write_text(code,encoding="utf-8")
            assert run(["node","--experimental-strip-types",p.name],base)==(0,expected,"")
        check(intro+"\n"+calculation,"Marcador 24 true\n")
        check(bridge,"20\n2\n")
        # Sin recalcular después de la reasignación, el segundo resultado queda obsoleto.
        mutated=bridge.replace("\nsubtotal = bolsas * precioBolsa;\n","\n")
        assert mutated!=bridge
        check(mutated,"20\n20\n")
        check(difficult,"18 10 28\n0 10 10\n")
        mutated=difficult.replace("subtotalVasos + subtotalPlatos","subtotalVasos * subtotalPlatos")
        assert mutated!=difficult
        check(mutated,"18 10 180\n0 10 0\n")
        print("TypeScript 02: cinco comprobaciones de comportamiento Node con eliminación de tipos; dos omisiones/operaciones erróneas detectadas, tsc pendiente.")
    print("Total: 9 comprobaciones de comportamiento, 3 controles negativos. No certifica aprendizaje.")


if __name__=="__main__":
    main()
