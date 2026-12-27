"""Auditoría de señales específicas; no sustituye la revisión humana ni la ejecución.

Los recorridos pueden combinar capítulos, usar requisitos auxiliares o agrupar
repasos. Solo contrastamos referencias explícitas y estructuras reconocidas. Una
coincidencia textual no certifica una fuga ni una prueba discriminante.
"""
import csv
import re
from collections import defaultdict
from functools import lru_cache
from urllib.parse import unquote, urlsplit

from verificar_catalogo import HEADING, LINK, normalize, slug, visible_lines

PIPE = re.compile(r"(?<!\\)\|")
BARE_CHAPTER = re.compile(r"^\s*(\d{2})(?=\s*(?:[·:–—-]|$))")
RANGE_ONLY = re.compile(r"^\s*\d{2}(?:\s*[–—-]\s*\d{2})?(?:\s*,\s*\d{2}(?:\s*[–—-]\s*\d{2})?)*\s*$")
RANGE_ANY = re.compile(r"\b(\d{2})\s*[–—-]\s*(\d{2})\b")
MODULE_LABEL = re.compile(r"\b(?:módulo|modulo|evaluaci[oó]n|tramo)\s+([\da-z]+)\b", re.I)
RECOVERY_INTERVAL = re.compile(r"(?:\b24\s*(?:h|horas)|\b(?:7|30)\s*d[ií]as)", re.I)
SOLUTION_LABEL = re.compile(r"\b(?:rectifica|soluci[oó]n|respuest[ao]|resultado esperado|diagn[oó]stico)", re.I)
SOLUTION_FILENAME = re.compile(r"rectifica|soluci[oó]n", re.I)
REVEAL_LABEL = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*|#{2,6}\s*)(?:(?:soluci[oó]n|respuesta|resultado esperado|resoluci[oó]n|comprobaci[oó]n|verificaci[oó]n))(?:[^\n]*?)", re.I)
REVEAL_DETAIL = re.compile(r"(?:\b(?:da|debe dar|produce|resulta|devuelve|falla|detecta|rechaza|equivale|correct[ao]|incorrect[ao])\b.{0,85}\b\d+\b|\b\d+\b.{0,60}\b(?:falla|correct[ao]|rechaz|pesos|detecta)|\b\w+\s*→\s*\w+)",re.I)
CODE_START = re.compile(r"^(?:(?:SELECT|WITH|CREATE|ALTER|DROP|INSERT|UPDATE|DELETE|GRANT|REVOKE|USE|EXPLAIN|SHOW|BEGIN|ROLLBACK|COMMIT|MERGE)\b|(?:SELECT\s*\w)|(?:git|gh|printf|echo|grep|find|sort|wc|cat|chmod|Get-\w+|Set-\w+|db\.)\s*|(?:print|Console\.WriteLine|puts|printf|input)\s*\()", re.I)
PARTIAL = re.compile(r"_{2,}|\.\.\.|…|<[^>]+>|\b(?:completa|rellena|el[ií]ge|elige|decide|sustituye)\b", re.I)
PREFIX_HINT = re.compile(r"^(?:modelo incompleto\s*\(adáptalo al caso\)|estructura parcial|modelo parcial)\s*:\s*", re.I)


def table_cells(line):
    """Separa barras de tubería escapadas; las barras literales sin escape
    incluso en código son una estructura ambigua en GFM y deben revisarse."""
    return [c.strip().replace(r"\|","|") for c in PIPE.split(line.strip().strip("|"))]


def matrix_rows(matrix, mark):
    if matrix.suffix.casefold() == ".csv":
        with matrix.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            for line, row in enumerate(reader, 2):
                if None in row or any(v is None for v in row.values()):
                    mark("ESTRUCTURA_MATRIZ",matrix,line,"fila CSV con número de columnas distinto del encabezado")
                yield line, {normalize(k): v or "" for k,v in row.items() if k}
    elif matrix.suffix.casefold() == ".md":
        header=None
        for line, raw in visible_lines(matrix.read_text(encoding="utf-8")):
            if not raw.strip().startswith("|"):
                header=None
                continue
            cells=table_cells(raw)
            if header is None:
                if any(re.search(r"concepto|competencia",c,re.I) for c in cells) and any(re.search(r"intro|explicaci",c,re.I) for c in cells):
                    header=[normalize(c) for c in cells]
                continue
            if all(re.fullmatch(r":?-{2,}:?",c) for c in cells):
                continue
            if len(cells)!=len(header):
                mark("ESTRUCTURA_MATRIZ",matrix,line,f"tabla Markdown: {len(cells)} celdas para {len(header)} columnas; comprobar barras escapadas")
                continue
            yield line, dict(zip(header,cells))


def chapter_numbers(value, bare=True):
    # Solo referencias locales; no comparamos el número de lección de otra guía.
    refs=[int(n) for n in re.findall(r"(?:^|\()\s*(?:\./)?capitulos/(\d{2})-[^\s)#]+\.md",value,re.I)]
    if bare and (m:=BARE_CHAPTER.match(value)):
        refs.append(int(m.group(1)))
    return set(refs)


def requirement_numbers(value):
    refs=chapter_numbers(value,bare=False)
    if RANGE_ONLY.fullmatch(value):
        refs.update(int(n) for n in re.findall(r"\b\d{2}\b",value))
    return refs


def local_target(source,target):
    s=urlsplit(target.strip("<>"))
    if s.scheme or s.netloc:
        return None,""
    return (source.parent/unquote(s.path)).resolve() if s.path else source,unquote(s.fragment)


def module_key(anchor):
    return normalize(anchor).replace("ó","o")


@lru_cache(maxsize=1024)
def anchors_in(path):
    if not path.is_file() or path.suffix.casefold()!=".md":
        return set()
    headings=set()
    body="\n".join(x for _,x in visible_lines(path.read_text(encoding="utf-8")))
    for line in body.splitlines():
        if m:=HEADING.match(line):
            base=slug(m.group(1)); anchor=base; count=1
            while anchor in headings:
                anchor=f"{base}-{count}";count+=1
            headings.add(anchor)
    return headings|set(re.findall(r"\b(?:id|name)=[\"']([^\"']+)[\"']",body))


def module_end(matrix,value,index):
    """Resuelve el módulo exacto por enlace/ancla o rótulo inequívoco."""
    ends=set()
    for _,_,target in LINK.findall(value):
        d,f=local_target(matrix,target)
        if d is not None and f:
            ends.update(end for path,_,end,a,_ in index if path==d and module_key(f) in {module_key(k) for k in a})
    if not ends:
        label=MODULE_LABEL.search(value)
        if label:
            key=label.group(1).lower().lstrip("0") or "0"
            for _,name,end,anchors,_ in index:
                labels=[MODULE_LABEL.search(name)]+[MODULE_LABEL.search(a.replace("-"," ")) for a in anchors]
                if any(m and (m.group(1).lower().lstrip("0") or "0")==key for m in labels):
                    ends.add(end)
    return next(iter(ends)) if len(ends)==1 else None


def inspect_matrix(matrix,index,metrics,mark):
    parsed=0
    for line,fields in matrix_rows(matrix,mark):
        parsed+=1
        def value(pred):
            return " · ".join(v for k,v in fields.items() if pred(k) and v.strip())
        intro=value(lambda k:"intro" in k)
        explanation=value(lambda k:"explicaci" in k)
        example=value(lambda k:"ejemplo" in k)
        practice=value(lambda k:"primera pr" in k)
        evaluation=value(lambda k:"evaluaci" in k and ("primera" in k or "acumulativa" in k or "evidencia" in k))
        requirements=value(lambda k:"requisito" in k or "conocimientos previos" in k)
        evidence=value(lambda k:"evidencia" in k)
        concept=value(lambda k:"concepto" in k or "competencia principal" in k)
        klass=value(lambda k:"clase" in k)
        # Los formatos combinados se leen como tal, no se inventa una referencia por columna.
        missing=[name for name,v in (("concepto",concept),("introducción",intro),("explicación",explanation),("ejemplo",example),("práctica",practice),("evaluación",evaluation),("requisitos",requirements),("evidencia",evidence)) if not v]
        if missing:
            mark("DEPENDENCIAS_CAMPOS",matrix,line,"campo no identificado o vacío: "+", ".join(missing))
        if re.match(r"^\s*[BCD]\b",klass):
            metrics["filas_matriz_auxiliares_o_futuras"]+=1
            continue
        i,e,x,q=(chapter_numbers(v) for v in (intro,explanation,example,practice))
        taught=i|e|x
        end=module_end(matrix,evaluation,index)
        if q and taught:
            metrics["filas_matriz_orden_practica_explicito"]+=1
            if max(taught)>min(q):
                mark("DEPENDENCIAS_ORDEN",matrix,line,"introducción, explicación o ejemplo posterior a primera práctica explícita; comprobar secuencia")
        else:
            metrics["filas_matriz_practica_sin_capitulo_explicito"]+=1
        if taught and end is not None:
            metrics["filas_matriz_orden_evaluacion_explicito"]+=1
            if max(taught)>end:
                mark("DEPENDENCIAS_EVALUACION_FUTURA",matrix,line,f"se declara aprendizaje en {max(taught):02} pero el primer cierre identificable es {end:02}")
            if q and min(q)>end:
                mark("DEPENDENCIAS_EVALUACION_FUTURA",matrix,line,"primera práctica explícita posterior al cierre de la primera evaluación")
        req=requirement_numbers(requirements)
        if req and i:
            metrics["filas_matriz_requisito_explicito"]+=1
            if max(req)>=min(i):
                mark("DEPENDENCIAS_REQUISITO",matrix,line,f"prerrequisito explícito {max(req):02} no anterior a introducción {min(i):02}; revisar si es auxiliar o referencia deliberada")
        # No inferimos equivalencias semánticas a partir del nombre de un concepto.
    metrics["filas_matriz_"+matrix.suffix.casefold().lstrip(".")]+=parsed


def module_index(evaluations,modules):
    result=[]
    for p in evaluations:
        for name,start,end,segment,anchors in modules(p):
            recovery=set(re.findall(r"\b(?:id|name)=[\"']((?:recuper|repaso|transfer)[^\"']*)[\"']",segment,re.I))
            recovery.update(slug(m.group(1)) for l in segment.splitlines() if (m:=HEADING.match(l)) and re.search(r"recuperaci|repaso|transferencia",m.group(1),re.I))
            result.append((p,name,end,anchors,recovery))
    return result


def exact_rectification(eval_file,name,segment,anchors):
    keys={module_key(a) for a in anchors}
    for _,label,target in LINK.findall(segment):
        d,f=local_target(eval_file,target)
        if d is None or not f or not SOLUTION_FILENAME.search(d.name):
            continue
        if module_key(f) in keys and f in anchors_in(d):
            return True
        # Un rótulo de recuperación no sustituye la rectificación del módulo.
    return False


def inspect_recovery(chapter,number,index,metrics,mark):
    for line,text in visible_lines(chapter.read_text(encoding="utf-8")):
        if not RECOVERY_INTERVAL.search(text):
            continue
        for _,_,target in LINK.findall(text):
            path,fragment=local_target(chapter,target)
            for eval_file,name,end,anchors,recovery in index:
                if path!=eval_file or fragment not in recovery or number>=end:
                    continue
                # Si la remisión está expresamente diferida, no exigimos que el alumno
                # resuelva ahora: «al terminar el módulo», «después de completar».
                if (re.search(r"(?:al|despu[eé]s de|cuando)\s+(?:hayas\s+)?(?:terminar|completar|finalizar|terminado|completado|finalizado|termines|completes|finalices).{0,45}(?:m[oó]dulo|tramo)",text,re.I)
                    or re.search(r"cuando tengas sus requisitos.{0,60}antes de terminar el tramo",text,re.I)):
                    metrics["repasos_de_modulo_diferidos_explicitamente"]+=1
                    continue
                metrics["repasos_antes_de_cierre_detectados"]+=1
                mark("REPASO_FUTURO",chapter,line,f"actividad de recuperación del módulo que cierra en {end:02}; comprobar si exige conceptos aún no enseñados")


def hint_groups(path,pattern):
    """Identifica ayuda numerada asociada a cada encabezado cercano."""
    raw=path.read_text(encoding="utf-8")
    headers=list(re.finditer(r"^\s*#{1,6}\s+([^\n]+)",raw,re.M))
    groups=defaultdict(list)
    for m in pattern.finditer(raw):
        prev=next((h for h in reversed(headers) if h.start()<m.start()),None)
        key=(prev.start(),prev.group(1)) if prev else (-1,"sin encabezado")
        groups[key].append(m)
    return groups


def compare_text(value):
    value=PREFIX_HINT.sub("",value.strip())
    value=value.strip().strip("`").strip().rstrip(";").rstrip(".")
    return re.sub(r"\s*([(),=<>])\s*",r"\1",normalize(value))


def answer_candidates(hint,solution):
    text=PREFIX_HINT.sub("",hint.strip())
    if PARTIAL.search(text):
        return False
    norm=compare_text(text)
    if len(norm)<16:
        return False
    # Código: coincidencia de una instrucción, no solo nombre del comando.
    if CODE_START.match(text.strip("`")):
        return norm in compare_text(solution)
    # Texto exacto distinto de títulos, acepta coincidencia solo suficientemente larga.
    return len(norm)>=36 and norm in compare_text(solution)


def inspect_hints(path,pattern,solutions,metrics,mark):
    raw=path.read_text(encoding="utf-8")
    groups=hint_groups(path,pattern)
    matches=[m for group in groups.values() for m in group]
    metrics["pistas_numeradas_totales"]+=len(matches)
    metrics["grupos_pistas_detectados"]+=len(groups)
    solution_text=[(s,s.read_text(encoding="utf-8")) for s in solutions if s.is_file()]
    for (_,heading),items in groups.items():
        positions=[int(m.group(1)) for m in items]
        line=raw[:items[0].start()].count("\n")+1
        if positions==[1,2,3,4]:
            metrics["grupos_pistas_cuatro_en_orden"]+=1
        else:
            mark("PISTA_DISTRIBUCION",path,line,f"{heading}: se hallan posiciones {positions}; revisar grupo de cuatro por reto")
        bodies=[normalize(m.group(2)) for m in items]
        if len(set(bodies))!=len(bodies) or any(not b for b in bodies):
            mark("PISTA_PROGRESION",path,line,f"{heading}: alguna ayuda vacía o idéntica dentro del reto")
        for m in items:
            if solution_text:
                metrics["pistas_contraste_textual_total"]+=1
            else:
                metrics["pistas_sin_rectificacion_asociada_para_contraste"]+=1
            position=int(m.group(1))
            if position==4:
                metrics["cuartas_pistas_revisadas_textualmente"]+=1
                if path.parts and "bases-de-datos" in path.parts:
                    metrics["cuartas_pistas_bases_de_datos"]+=1
            for s,body in solution_text:
                if answer_candidates(m.group(2),body):
                    mark("PISTA_POSIBLE_RESPUESTA",path,raw[:m.start()].count("\n")+1,f"pista {position} coincide textualmente con rectificación {s.name}; revisar si todavía exige una decisión")
                    break


def inspect_reveal(path,metrics,mark):
    """Señal de nota de solución visible que contiene resultados concretos.
    Ignora bloques desplegables y código. El editor debe decidir qué dato
    constituye aceptación legítima y qué revela el ejercicio."""
    depth=0
    for line,text in visible_lines(path.read_text(encoding="utf-8")):
        depth+=len(re.findall(r"<details\b",text,re.I))
        # Detecta también el caso escrito con número en palabras y la
        # combinación «repaso ... original ... falla ... cuatro».
        explicit_diagnosis = bool(re.search(r"(?:original|defectuos[ao]|mutaci[oó]n).{0,60}(?:falla|rechaza|detecta|produce|acepta).{0,65}\b(?:cero|uno|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|\d+)\b",text,re.I))
        if depth==0 and REVEAL_LABEL.search(text) and (REVEAL_DETAIL.search(text) or explicit_diagnosis):
            metrics["notas_resultado_visibles_detectadas"]+=1
            mark("RESPUESTA_VISIBLE",path,line,"nota de solución/comprobación con dato concreto fuera de desplegable; revisar si anticipa respuesta")
        depth=max(0,depth-len(re.findall(r"</details>",text,re.I)))


def weak_boundary_candidates(path,modules,mark,metrics):
    """Detección acotada: intervalo explícito de enteros y lista de pruebas
    explícita. No infiere todos los estados de negocio ni prueba semántica."""
    for name,start,end,segment,anchors in modules(path):
        for match in re.finditer(r"\b(?:entre|rango|intervalo)\s+(\d+)\s*(?:y|a|–|-)\s*(\d+)\b",segment,re.I):
            low,high=map(int,match.groups())
            if high-low<2:
                continue
            # Solo lista sintácticamente identificable, no cifras mezcladas en datos.
            tests=re.search(r"\b(?:entradas?|casos?|prueba|prueba con)\s+((-?\d+\s*[,;]\s*){2,}-?\d+)\b",segment[match.end():],re.I)
            if tests is None:
                continue
            values=[int(v) for v in re.findall(r"-?\d+",tests.group(1))]
            if low in values and high in values:
                metrics["intervalos_con_lista_de_casos_detectados"]+=1
                if not any(low<v<high for v in values):
                    mark("CASOS_INTERIORES",path,0,f"{name}: el intervalo {low}–{high} tiene extremos pero no interior en una lista de casos; revisar mutación que solo acepta extremos")
