#!/usr/bin/env python3
"""Señales revisables de calidad pedagógica. No juzga automáticamente comprensión, corrección ni aprendizaje."""
import argparse
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path
from verificar_catalogo import chapter_files, links_in, normalize, slug, visible_lines
from pedagogia_semantica import (anchors_in, exact_rectification, inspect_hints, inspect_matrix,
    inspect_recovery, inspect_reveal, module_index, weak_boundary_candidates, SOLUTION_FILENAME)

EVAL_NAMES = {"EVALUACIONES-ACUMULATIVAS.MD", "EVALUACIONES.MD",
              "EVALUACIONES-POR-MODULOS.MD", "EVALUACION-ACUMULATIVA.MD"}
MODULE = re.compile(r"^##\s+(.+)$", re.M)
RANGE = re.compile(r"\b(\d{2})\s*[–—-]\s*(\d{2})\b")
HINT = re.compile(r"<details\b[^>]*>\s*<summary[^>]*>\s*(?:Pista\s+)?([1-4])\b.*?</summary>(.*?)</details>", re.I|re.S)
GENERIC = re.compile(
    r"\b(?:otro caso difícil con datos ficticios|otro caso difícil|"
    r"plantea (?:un |otro )?caso nuevo|crea un caso nuevo|caso análogo al difícil|"
    r"repite el reto (?:fácil|difícil)|variante del reto difícil|"
    r"repite (?:la |el )?(?:práctica|ejercicio) con (?:otros|nuevos) datos)\b", re.I
)
PREVIOUS = re.compile(r"(?:recuerda|recupera|sin consultar|sin mirar|sin volver|repasa|vuelve a|del|en el).{0,90}(?:capítulo anterior|lección anterior)", re.I)
REASON = re.compile(r"\*\*Razón y comprobación:\*\*\s*(.+)", re.I)
RECOVERY = re.compile(r"(?:30\s*(?:días|d\b)|treinta días)", re.I)
PRACTICE_HEADING = re.compile(r"^#{2,4}\s+(?:Tres (?:retos|prácticas)|Comprueba tu autonomía|Prácticas independientes|Retos independientes)", re.I)
NAV = re.compile(r"\[([^\]]*(?:siguiente|continúa|continua|próximo|proximo)[^\]]*)\]\(", re.I)

def read(p):
    return p.read_text(encoding="utf-8")

def modules(path):
    """Módulos identificados únicamente por rango en su título o primeras líneas."""
    body = "\n".join(l for _, l in visible_lines(read(path)))
    h = list(MODULE.finditer(body))
    for i, m in enumerate(h):
        name = m.group(1)
        segment = body[m.end():h[i+1].start() if i+1<len(h) else len(body)]
        rang = RANGE.search(name) or RANGE.search("\n".join(segment.strip().splitlines()[:4]))
        if rang and re.search(r"módulo|tramo|después de|^\d{2}",name,re.I):
            # ID situado justo antes del título o al inicio de sección; nunca el del módulo siguiente.
            prev="\n".join(body[:m.start()].rstrip().splitlines()[-2:])
            near=prev+"\n"+"\n".join(segment.strip().splitlines()[:2])
            manual=set(re.findall(r'\b(?:id|name)=["\']([^"\']+)["\']',near))
            yield name, int(rang.group(1)), int(rang.group(2)), segment, {slug(name)}|manual

def inspect(root):
    rows=[]
    def mark(kind, p, line, message):
        rows.append((kind,p.relative_to(root).as_posix(),line,message))
    chapters=chapter_files(root)
    by_route=defaultdict(dict)
    hint_occ=defaultdict(list)
    review_occ=defaultdict(list)
    metrics=Counter()
    # Las pistas se auditan por archivo único, incluso si están enlazadas desde más de un lugar.
    hint_solutions=defaultdict(set)
    anchors_in.cache_clear()
    for p in chapters:
        route=p.parent.parent
        number=int(p.name[:2])
        by_route[route][number]=p
        body=read(p)
        visible=list(visible_lines(body))
        refs=list(links_in(root,p))
        # Capítulos iniciales: una remisión de navegación no es una actividad.
        for n,line in visible:
            if number==1 and PREVIOUS.search(line) and not line.startswith("["):
                mark("INTRO",p,n,"posible requisito de un capítulo anterior inexistente")
            if RECOVERY.search(line):
                if GENERIC.search(line):
                    mark("REPASO",p,n,"repaso de 30 días posiblemente genérico; comprobar datos y objetivo")
                segment=normalize(line)
                if len(segment)>20:
                    review_occ[segment].append((p,n))
            if re.search(r"[a-záéíóúñ]\.{2}(?!\.)",line) and not line.startswith(("|","[")):
                mark("PUNTUACION",p,n,"doble punto final; comprobar si es frase o literal")
        # Nav al principio puede servir de atajo; el aviso no lo prohíbe.
        prediction=next((n for n,line in visible if re.search(r"\b(?:predice|predicción|anticipa)\b",line,re.I)),None)
        result=next((n for n,line in visible if re.search(r"^\s*(?:\*\*|#{1,6}\s*)(?:resultado esperado|salida esperada|comprueba:)\b",line,re.I)),None)
        if prediction and result and result<prediction:
            mark("PREDICCION",p,result,"posible resultado presentado antes de la primera predicción")
        practice=next((n for n,line in visible if PRACTICE_HEADING.search(line)),None)
        after=[n for n,line in visible if NAV.search(line)]
        if practice and after and not any(n>practice for n in after):
            mark("NAVEGACION",p,after[0],"solo se identifica enlace siguiente antes de los retos; revisar recorrido")
        hint_refs={(d,f) for _,_,_,_,d,f in refs if d and d.is_file() and "pistas" in d.name.casefold()}
        hints={d for d,_ in hint_refs}
        solutions={d for _,_,_,_,d,_ in refs if d and d.is_file() and ("rectifica" in d.name.casefold() or "solucion" in d.name.casefold())}
        for hint in hints:
            hint_solutions[hint].update(solutions)
        inspect_reveal(p,metrics,mark)
        max_positions=0
        for d,fragment in hint_refs:
            h=read(d)
            if fragment:
                headers=list(MODULE.finditer(h))
                for idx,m in enumerate(headers):
                    if slug(m.group(1))==fragment:
                        h=h[m.end():headers[idx+1].start() if idx+1<len(headers) else len(h)]
                        break
                else:
                    # Explicit anchor, if provided, delimits at the next same-level title.
                    marker=re.search(r'<a\s+(?:id|name)=["\']'+re.escape(fragment)+r'["\'][^>]*>',h)
                    if marker:
                        remainder=h[marker.end():]
                        next_marker=re.search(r'<a\s+(?:id|name)=["\'][^"\']+["\'][^>]*>',remainder)
                        h=remainder[:next_marker.start()] if next_marker else remainder
                    else:
                        continue
            max_positions=max(max_positions,len(list(HINT.finditer(h))))
        if max_positions>=12:
            metrics["capitulos_12_ayudas_detectadas"]+=1
        elif hints:
            mark("AYUDA_COBERTURA",p,0,f"se detectan {max_positions} ayudas numeradas en un recurso; revisar 4 por reto")
        metrics["capitulos"]+=1
        metrics["capitulos_con_pistas"]+=bool(hints)
        metrics["capitulos_con_solucion"]+=bool(solutions)
    for route, nums in by_route.items():
        evaluations=[p for p in route.rglob("*.md") if p.name.upper() in EVAL_NAMES]
        index=module_index(evaluations,modules)
        for number,chapter in nums.items():
            inspect_recovery(chapter,number,index,metrics,mark)
        if not evaluations:
            mark("EVALUACION",route,0,"no se detecta archivo de evaluación acumulativa; revisar plan")
        for eval_file in evaluations:
            items=list(modules(eval_file))
            raw_eval=read(eval_file)
            inspect_reveal(eval_file,metrics,mark)
            weak_boundary_candidates(eval_file,modules,mark,metrics)
            if re.search(r"(?:(?:/|sobre|máximo(?: de)?)\s*(?:8|10)\b|cuatro criterios.{0,40}0.{0,8}2)",raw_eval,re.I) and not re.search(r"(?:100 puntos|/100|rúbrica común|proporción)",raw_eval,re.I):
                mark("RUBRICA",eval_file,0,"escala local detectada sin correspondencia explícita con rúbrica común")
            if not items:
                mark("EVALUACION",eval_file,0,"no se reconocen rangos de módulos; cotejar manualmente")
            for name,start,end,segment,anchors in items:
                metrics["modulos_detectados"]+=1
                if exact_rectification(eval_file,name,segment,anchors):
                    metrics["modulos_rectificacion_directa"]+=1
                else:
                    mark("RECTIFICACION_MODULO",eval_file,0,f"{name}: no se identifica enlace directo a su rectificación específica")
                close=nums.get(end)
                if close:
                    links=list(links_in(root,close))
                    found=any(d==eval_file and f in anchors for _,_,_,_,d,f in links)
                    if found:
                        metrics["modulos_enlace_directo"]+=1
                    else:
                        mark("EVALUACION",close,0,f"revisar acceso directo a {eval_file.name} · {name}")
                    if close.name not in segment:
                        mark("RETORNO",eval_file,0,f"{name}: comprobar retorno directo al capítulo {end:02}")
                    if "RUBRICAS-DE-EVALUACION.md" not in segment:
                        mark("RUBRICA",eval_file,0,f"{name}: comprobar acceso local a rúbrica y escala")
                else:
                    mark("EVALUACION",eval_file,0,f"{name}: cierre aún no publicado o rango por revisar")
        matrices=[p for p in route.rglob("*") if p.is_file() and ((("matriz" in p.name.casefold()) and any(term in p.name.casefold() for term in ("conocimiento","dependencia","competencia"))) or p.name.casefold()=="dependencias-aprendizaje.md")]
        if not matrices:
            mark("DEPENDENCIAS",route,0,"no se encuentra matriz de conocimientos; revisar cada requisito y orden")
        else:
            metrics["guias_con_matriz_detectada"]+=1
            # Orden y campos de ambas representaciones. Un dato textual sin
            # referencia precisa se cuenta aparte; no se considera validado.
            for matrix in matrices:
                metrics["matrices_"+matrix.suffix.casefold().lstrip(".")]+=1
                inspect_matrix(matrix,index,metrics,mark)
        for p in route.rglob("*.md"):
            raw_text=read(p)
            vis="\n".join(line for _,line in visible_lines(raw_text))
            if len(re.findall(r"<details\b",vis,re.I)) != len(re.findall(r"</details>",vis,re.I)):
                mark("DESPLEGABLE",p,0,"desplegable posiblemente sin cierre")
            for line_no,line in visible_lines(raw_text):
                if (re.search(r"^\s*\*\*(?:Siguiente|Continuar)[^\n]*:\*\*[^\n]*\[[^\]\n]*$",line,re.I)
                    or re.search(r"(?:^|[·|]\s*)\[(?:\d{2}|Siguiente|Anterior)(?:\s*[^\]\n]*)?$",line,re.I)):
                    mark("NAVEGACION",p,line_no,"enlace de navegación posiblemente incompleto")
            name=p.name.casefold()
            if "pistas" in name:
                linked={d for _,_,_,_,d,_ in links_in(root,p)
                        if d and d.is_file() and SOLUTION_FILENAME.search(d.name)}
                inspect_hints(p,HINT,hint_solutions[p]|linked,metrics,mark)
                for m in HINT.finditer(read(p)):
                    content=normalize(m.group(2))
                    if len(content)>18:
                        hint_occ[content].append((p,read(p)[:m.start()].count("\n")+1,int(m.group(1))))
                # Una pista reiterada dentro de un archivo puede servir si los retos comparten regla;
                # el editor decide si realmente aporta información adicional.
                for content,count in Counter(normalize(m.group(2)) for m in HINT.finditer(read(p))).items():
                    if count>=3 and len(content)>18:
                        mark("PISTA",p,0,f"misma ayuda repetida {count} veces: {content[:95]}")
            if "rectifica" in name or "rectificacion" in name:
                reasons=[normalize(m.group(1)) for m in REASON.finditer(read(p))]
                for reason,count in Counter(reasons).items():
                    if count>=3 and len(reason)>25:
                        mark("RECTIFICACION",p,0,f"misma razón para {count} actividades: {reason[:95]}")
                # Enunciados repetidos no son error por sí mismos. Se revisa si luego se resuelven.
                if any(l.strip().startswith("**Aceptación:**") for _,l in visible_lines(read(p))):
                    mark("RECTIFICACION",p,0,"criterio de aceptación en solución; comprobar desarrollo, no solo repetición")
    for content, occurrences in hint_occ.items():
        files={p for p,_,_ in occurrences}
        if len(files)>=4:
            for p,n,pos in occurrences:
                mark("PISTA_INTERCAPITULO",p,n,f"ayuda {pos} idéntica en {len(files)} archivos; revisar pertinencia")
    for line,occurrences in review_occ.items():
        if len(occurrences)>=4:
            for p,n in occurrences:
                mark("REPASO_REPETIDO",p,n,f"repaso idéntico en {len(occurrences)} capítulos; revisar")
    metrics["guias"]=len(by_route)
    return sorted(set(rows)), metrics

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raiz",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--hallazgos",type=Path)
    args=parser.parse_args()
    rows,metrics=inspect(args.raiz.resolve())
    if args.hallazgos:
        with args.hallazgos.open("w",encoding="utf-8",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["tipo","archivo","linea","senal"])
            writer.writerows(rows)
    print("Métricas de detección:",dict(metrics))
    print("Señales por familia:",dict(Counter(r[0] for r in rows)))
    print(f"Total señales: {len(rows)}. Son candidatas, no una nota de aprendizaje ni un recuento de fallos demostrados.")
    print("Las familias ESTRUCTURA_* describen un hecho sintáctico observable; las demás orientan revisión semántica. Un campo no interpretable no se declara comprobado.")
if __name__=="__main__":
    main()
