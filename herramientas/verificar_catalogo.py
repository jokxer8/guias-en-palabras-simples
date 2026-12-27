#!/usr/bin/env python3
"""Inventario y comprobaciones estructurales. No certifica aprendizaje ni ejecución de ejemplos."""
import argparse
import csv
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

CHAPTER = re.compile(r"^\d{2}-.*\.md$")
SUPPLEMENT = re.compile(r"(?:-pistas|-rectifica-tu-solucion)\.md$")
LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(([^\s)]+)\)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING = re.compile(r"^\s*#{1,6}\s+(.+?)\s*#*\s*$")

def visible_lines(text):
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        mark = FENCE.match(line)
        if mark:
            char = mark.group(1)[0]
            if fence is None:
                fence = char
            elif char == fence:
                fence = None
            continue
        if fence is None:
            yield n, line

def normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())

def slug(text):
    text = re.sub(r"[`*_]", "", text)
    return re.sub(r"[^\w\- ]", "", unicodedata.normalize("NFC", text).lower()).replace(" ", "-")

def chapter_files(root):
    return sorted(p for p in root.glob("*/*/capitulos/*.md")
                  if CHAPTER.match(p.name) and not SUPPLEMENT.search(p.name))

def links_in(root, path):
    raw = path.read_text(encoding="utf-8")
    for n, line in visible_lines(raw):
        for image, label, target in LINK.findall(re.sub(r"`+[^`]*`+", "", line)):
            target = target.strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                yield n, image, label, target, None, None
                continue
            dest = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            fragment = unquote(parsed.fragment)
            yield n, image, label, target, dest, fragment

def chapter_row(root, path):
    route = path.parent.parent
    number = path.name[:2]
    rel = path.relative_to(root).as_posix()
    txt = path.read_text(encoding="utf-8")
    ls = list(visible_lines(txt))
    headings = [normalize(m.group(1)) for _, l in ls if (m := HEADING.match(l))]
    dup_h = [h for h, c in Counter(headings).items() if c > 1]
    # Only substantial repeated prose lines outside code, not navigation or table.
    prose = [normalize(l) for _, l in ls if len(l.strip()) >= 90 and not l.lstrip().startswith(("#", "|", "[", "!", "-", "*", "<"))]
    dup_p = [p[:120] for p, c in Counter(prose).items() if c > 1]
    refs = [dest for _, _, _, _, dest, _ in links_in(root, path) if dest and dest.exists() and (dest == root or root in dest.parents)]
    hints = [p for p in refs if "pistas" in p.name.lower()]
    solutions = [p for p in refs if "solucion" in p.name.lower() or "solución" in p.name.lower() or "rectifica" in p.name.lower()]
    imgs = [p for p in refs if p.suffix.lower() in {".svg", ".png", ".jpg", ".webp", ".jpeg"}]
    body = "\n".join(line for _, line in ls)
    # A Mermaid code block is a diagram embedded in Markdown, not a missing local SVG.
    has_mermaid = bool(re.search(r"^\s*(?:```|~~~)mermaid\s*$",txt,re.M))
    # A source is a link, even where the author labels it by project rather than "Fuente".
    # This is detection only; the human review must judge whether the source is reliable.
    has_source = bool(re.search(r"https?://", body))
    has_validation = bool(re.search(r"verificaci[oó]n|validaci[oó]n|comprobaci[oó]n|no (se )?ejecut", body, re.I))
    issues = []
    if dup_h: issues.append("encabezado repetido: " + "; ".join(dup_h))
    if dup_p: issues.append("prosa repetida: " + "; ".join(dup_p))
    if not hints: issues.append("sin enlace identificable a pistas")
    if not solutions: issues.append("sin enlace identificable a rectificación")
    if not imgs and not has_mermaid: issues.append("sin imagen local ni diagrama Mermaid detectados")
    if not has_source: issues.append("fuentes no detectadas por heurística")
    if not has_validation: issues.append("estado de comprobación no detectado")
    for index in [route / "capitulos/README.md", route / "PLAN-MAESTRO.md"]:
        if not index.exists(): issues.append("falta " + index.name)
        elif path.name not in index.read_text(encoding="utf-8"):
            issues.append("capítulo no enlazado en " + index.relative_to(route).as_posix())
    return {
        "guia": route.relative_to(root).as_posix(), "capitulo": number,
        "archivo": rel, "pistas": "; ".join(p.relative_to(root).as_posix() for p in sorted(set(hints))),
        "soluciones": "; ".join(p.relative_to(root).as_posix() for p in sorted(set(solutions))),
        "diagramas": "; ".join([p.relative_to(root).as_posix() for p in sorted(set(imgs))] + (["Mermaid integrado"] if has_mermaid else [])),
        "senal_automatica": "; ".join(issues) or "sin señales estructurales detectadas",
        "revision_pedagogica": "pendiente de revisión humana/semántica",
    }

def check(root):
    findings = []
    paths = sorted(p for p in root.rglob("*.md") if ".git" not in p.relative_to(root).parts)
    for p in paths:
        for n, image, label, target, dest, frag in links_in(root, p):
            if image and not label.strip():
                findings.append(("ERROR", p.relative_to(root).as_posix(), n, "imagen sin texto alternativo"))
            if dest is None: continue
            if dest != root and root not in dest.parents:
                findings.append(("ERROR", p.relative_to(root).as_posix(), n, "destino fuera del repositorio: " + target))
            elif not dest.exists():
                findings.append(("ERROR", p.relative_to(root).as_posix(), n, "enlace roto: " + target))
            elif frag and dest.is_file() and dest.suffix == ".md":
                visible = list(visible_lines(dest.read_text(encoding="utf-8")))
                headings = set()
                for _, line in visible:
                    if m := HEADING.match(line):
                        base = slug(m.group(1))
                        anchor = base
                        ordinal = 1
                        while anchor in headings:
                            anchor = f"{base}-{ordinal}"
                            ordinal += 1
                        headings.add(anchor)
                manual = re.findall(r'\b(?:id|name)=["\']([^"\']+)["\']', "\n".join(line for _, line in visible))
                if frag not in headings and frag not in manual:
                    findings.append(("AVISO", p.relative_to(root).as_posix(), n, "ancla no reconocida: " + target))
    for p in sorted(root.rglob("*.svg")):
        if ".git" in p.relative_to(root).parts: continue
        try:
            el = ElementTree.parse(p).getroot()
            ns = {"s": "http://www.w3.org/2000/svg"}
            if el.find("s:title", ns) is None or el.find("s:desc", ns) is None:
                findings.append(("AVISO", p.relative_to(root).as_posix(), 0, "SVG sin título o descripción"))
        except ElementTree.ParseError as exc:
            findings.append(("ERROR", p.relative_to(root).as_posix(), 0, f"SVG XML inválido: {exc}"))
    rows = [chapter_row(root, p) for p in chapter_files(root)]
    for row in rows:
        if row["senal_automatica"] != "sin señales estructurales detectadas":
            findings.append(("AVISO",row["archivo"],0,row["senal_automatica"]))
    # Check duplicate chapter numbers within route and gaps between published chapters.
    numbers = {}
    for row in rows:
        numbers.setdefault(row["guia"], []).append(int(row["capitulo"]))
    for guide, nums in numbers.items():
        if len(nums) != len(set(nums)):
            findings.append(("ERROR",guide,0,"numeración duplicada"))
        if sorted(set(nums)) != list(range(min(nums),max(nums)+1)):
            findings.append(("AVISO",guide,0,"numeración no consecutiva; verificar diseño"))
    # Navigation and catalogue checks. These are structural signals, not proof of a lesson's quality.
    guides = {}
    for row in rows:
        guides.setdefault(row["guia"], []).append(row)
    for guide, group in guides.items():
        group.sort(key=lambda x: int(x["capitulo"]))
        all_chapters = {r["archivo"] for r in group}
        for i, row in enumerate(group):
            p = root / row["archivo"]
            refs = {d.relative_to(root).as_posix() for _, _, _, _, d, _ in links_in(root,p) if d and d.exists() and (d == root or root in d.parents)}
            for neighbor in (i-1, i+1):
                if 0 <= neighbor < len(group) and group[neighbor]["archivo"] not in refs:
                    findings.append(("AVISO", row["archivo"], 0, "vecino no enlazado: "+group[neighbor]["archivo"]))
        for supplement in (root/guide).rglob("*.md"):
            if "pistas" not in supplement.name.lower() and "rectifica" not in supplement.name.lower(): continue
            if not any((d.relative_to(root).as_posix() in all_chapters or d.name.upper() in {"EVALUACIONES-ACUMULATIVAS.MD","EVALUACIONES.MD","EVALUACIONES-POR-MODULOS.MD","EVALUACION-ACUMULATIVA.MD"}) and d.exists() for _, _, _, _, d, _ in links_in(root,supplement) if d and (d == root or root in d.parents)):
                findings.append(("AVISO", supplement.relative_to(root).as_posix(), 0, "pista o rectificación sin enlace a capítulo; revisar"))
        plan=root/guide/"PLAN-MAESTRO.md"
        if plan.exists():
            pub = re.search(r"(\d+) publicados?\s*·\s*\d+ pendientes?",plan.read_text(encoding="utf-8"))
            if pub and int(pub.group(1)) != len(group):
                findings.append(("AVISO",guide+"/PLAN-MAESTRO.md",0,"recuento explícito distinto del inventario"))
        readme=root/guide/"README.md"
        if readme.exists():
            pub = re.search(r"(\d+) de \d+ capítulos publicados",readme.read_text(encoding="utf-8"))
            if pub and int(pub.group(1)) != len(group):
                findings.append(("AVISO",guide+"/README.md",0,"recuento explícito distinto del inventario"))
    readme = root/"README.md"
    if readme.exists():
        declared=re.search(r"(\d+) capítulos en (\d+) guías",readme.read_text(encoding="utf-8"))
        if declared and tuple(map(int,declared.groups())) != (len(rows),len(numbers)):
            findings.append(("ERROR","README.md",0,"recuento global no coincide con el inventario"))
    return rows, findings

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raiz", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--inventario", type=Path)
    ap.add_argument("--hallazgos", type=Path)
    args=ap.parse_args()
    root=args.raiz.resolve()
    rows, findings=check(root)
    if args.inventario:
        with args.inventario.open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    if args.hallazgos:
        with args.hallazgos.open("w",encoding="utf-8",newline="") as f:
            w=csv.writer(f);w.writerow(["tipo","archivo","linea","senal"]);w.writerows(findings)
    print(f"Capítulos inventariados: {len(rows)} / rutas: {len({r['guia'] for r in rows})}")
    for kind in ["ERROR","AVISO"]:
        selected=[f for f in findings if f[0]==kind]
        print(f"{kind}: {len(selected)}")
        for f in selected: print(" | ".join(map(str,f)))
    return int(any(f[0]=="ERROR" for f in findings))

if __name__=="__main__":
    sys.exit(main())
