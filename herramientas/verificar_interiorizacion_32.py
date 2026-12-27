"""Contrapruebas de tres lecciones ajenas a los ejemplos de la tercera auditoría.

Extrae los bloques literales. Usa carpetas temporales; C17 con GCC, Bash y
TypeScript ejecutado en Node con eliminación de tipos (NO compilación tsc).
No se ejecutan órdenes de las lecciones de forma indiscriminada.
"""
from pathlib import Path
import re
import subprocess
import tempfile
import sys

RAIZ = Path(__file__).resolve().parents[1]


def bloque(ruta, idioma, marcador):
    datos = (RAIZ / ruta).read_text(encoding="utf-8")
    candidatos = re.findall(rf"(?:~~~|```){idioma}\n(.*?)\n(?:~~~|```)", datos, re.S)
    resultado = [x for x in candidatos if marcador in x]
    assert len(resultado) == 1, (ruta, marcador, len(resultado))
    return resultado[0]


def proceso(args, cwd, codigo=0):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=10)
    assert r.returncode == codigo, (args, r.returncode, r.stderr)
    return r.stdout, r.stderr


def verificar_c():
    orig = bloque("programacion/c/capitulos/03-toma-decisiones-con-if-y-else.md", "c", "int compra = 89;")
    corr = bloque("programacion/c/practicas/03-rectifica-tu-solucion.md", "c", "int compra = 89;")
    assert orig.replace("compra >= 90", "compra > 90") == corr
    with tempfile.TemporaryDirectory() as d:
        carpeta = Path(d)
        for code, esperado in [(orig, ["Envío normal", "Envío gratuito", "Envío gratuito"]),
                               (corr, ["Envío normal", "Envío normal", "Envío gratuito"]),
                               (corr, ["Envío normal", "Envío normal", "Envío gratuito"])]:
            for valor, salida in zip([89, 90, 91], esperado):
                (carpeta / "main.c").write_text(code.replace("compra = 89;", f"compra = {valor};"), encoding="utf-8")
                assert proceso(["gcc", "-std=c17", "-Wall", "-Wextra", "-Werror", "-pedantic", "main.c", "-o", "prueba"], d) == ("", "")
                assert proceso(["./prueba"], d) == (salida + "\n", "")
    print("C17: 9 ejecuciones y compilaciones estrictas, incluido defecto en 90 y repetición restaurada.")


def verificar_ts():
    original = bloque("programacion/typescript/capitulos/04-condiciones-uniones-null-y-estrechamiento.md", "typescript", 'let contador:')
    corregido = bloque("programacion/typescript/practicas/04-rectifica-tu-solucion.md", "typescript", 'let contador:')
    repaso = bloque("programacion/typescript/practicas/04-rectifica-tu-solucion.md", "typescript", 'let lectura: number | string | null')
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "prueba.ts"
        for codigo, salidas in [(original, ["Sin registro", "13", "cerrado", "Sin registro"]),
                                (corregido, ["5", "13", "cerrado", "Sin registro"])]:
            for valor, esperado in zip(["0", "8", '"cerrado"', "null"], salidas):
                p.write_text(codigo.replace("= 0;", f"= {valor};", 1), encoding="utf-8")
                assert proceso(["node", str(p)], d) == (esperado+"\n","")
        for codigo, resultados in [(repaso, ["Bajo cero", "Lectura disponible", "Lectura disponible", "Mantenimiento", "Sin registro"]),
                                   (repaso.replace("lectura < 0", "lectura <= 0"), ["Bajo cero", "Bajo cero", "Lectura disponible", "Mantenimiento", "Sin registro"]),
                                   (repaso, ["Bajo cero", "Lectura disponible", "Lectura disponible", "Mantenimiento", "Sin registro"])]:
            for valor, esperado in zip(["-1","0","8",'"Mantenimiento"',"null"], resultados):
                p.write_text(codigo.replace("= -1;", f"= {valor};", 1), encoding="utf-8")
                assert proceso(["node",str(p)], d) == (esperado+"\n","")
    print("TypeScript/Node: 23 ejecuciones de comportamiento, defectos de cero detectados; tsc no comprobado.")


def verificar_bash():
    ruta = RAIZ / "sistemas-operativos/bash/capitulos/06-escribe-tu-primer-guion-con-una-decision.md"
    texto = ruta.read_text(encoding="utf-8")
    codigo = re.search(r"cat > saluda\.sh <<'BASH'\n(.*?)\nBASH", texto, re.S).group(1)
    mutante = codigo.replace("printf 'Hola, %s\\n' \"$nombre\"", "printf 'Hola, %s\\n' $nombre")
    assert mutante != codigo
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "saluda.sh"
        for actual, compuesto in [(codigo, "Hola, Ana Peña\n"), (mutante, "Hola, Ana\nHola, Peña\n"), (codigo, "Hola, Ana Peña\n")]:
            p.write_text(actual, encoding="utf-8")
            assert proceso(["bash",str(p),"Ana Peña"], d) == (compuesto,"")
            assert proceso(["bash",str(p),"Ana"], d) == ("Hola, Ana\n","")
            assert proceso(["bash",str(p)], d, 2) == ("","Falta el nombre.\n")
        aula = bloque("sistemas-operativos/bash/RECTIFICA-TU-SOLUCION-3.0.md", "bash", 'aula="${1-}"')
        (Path(d) / "aula.sh").write_text(aula, encoding="utf-8")
        assert proceso(["bash","-c","if bash aula.sh 'Sala Norte'; then printf 'Lista preparada\\n'; fi"], d) == ("Aula: Sala Norte\nLista preparada\n","")
        assert proceso(["bash","-c","if bash aula.sh; then printf 'Lista preparada\\n'; fi"], d) == ("","Falta el aula.\n")
    print("Bash: 11 ejecuciones; pérdida de comillas detectada pese a estado cero; decisión mediante estado comprobada.")


if __name__ == "__main__":
    verificar_c()
    verificar_ts()
    verificar_bash()
    print("43 ejecuciones aisladas; no demuestra aprendizaje ni otros entornos.", sys.version.split()[0])
