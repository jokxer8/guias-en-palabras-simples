"""Contraprueba local: 13 módulos, enlaces y caso Markdown de la evaluación 01–04.

No usa GitHub ni comprueba su interfaz. El criterio de ancla se limita a
los encabezados sencillos de los casos publicados y las anclas explícitas.
"""
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
GH = ROOT / 'control-de-versiones' / 'github'
ROUTES = (
    ROOT / 'control-de-versiones' / 'git',
    GH,
    ROOT / 'programacion' / 'algoritmia',
)
LINK = re.compile(r'\[[^\]]+\]\(([^()\n]+)\)')


def relative_link(source, target):
    path, _, anchor = target.partition('#')
    result = (source.parent / path).resolve()
    assert result.is_file(), (source, target)
    text = result.read_text()
    if anchor:
        assert f'<a id="{anchor}"></a>' in text, (source, target)
    return result


def module_checks():
    count = 0
    for route, expected in zip(ROUTES, (3, 7, 3)):
        evaluation = route / 'EVALUACION-ACUMULATIVA.md'
        rectification = route / 'practicas' / 'RECTIFICA-EVALUACIONES-ACUMULATIVAS.md'
        segments = re.split(r'(?m)^## Tramo ', evaluation.read_text())[1:]
        assert len(segments) == expected
        for segment in segments:
            anchor = re.search(r'<a id="(tramo-\d+-\d+)"></a>', segment)[1]
            direct = f'practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#{anchor}'
            assert LINK.findall(segment).count(direct) == 1
            assert relative_link(evaluation, direct) == rectification
            matches = re.split(r'(?m)^## Tramo ', rectification.read_text())[1:]
            rect = [m for m in matches if f'<a id="{anchor}"></a>' in m]
            assert len(rect) == 1
            links = LINK.findall(rect[0])
            assert f'../EVALUACION-ACUMULATIVA.md#{anchor}' in links
            assert any('RUBRICAS-DE-EVALUACION.md' in x for x in links)
            assert len([x for x in links if x.startswith('../capitulos/')]) == 2
            for target in links[:4]:
                relative_link(rectification, target)
            count += 1
    assert count == 13
    return count


def git(directory, *args):
    return subprocess.check_output(['git', '-C', str(directory), *args], text=True)


def title_anchor(heading):
    # Models the simple one-space heading rule of the exercise; not general GFM.
    return heading.lower().replace(' ', '-')


def check_destination(readme, manual, goal):
    target = LINK.search(readme)[1]
    path, _, fragment = target.partition('#')
    headings = re.findall(r'(?m)^## (.+)$', manual)
    return path == 'docs/manual.md' and fragment == title_anchor(goal) and goal in headings


def markdown_checks():
    exam = (GH / 'EVALUACION-ACUMULATIVA.md').read_text()
    solution = (GH / 'practicas' / 'RECTIFICA-EVALUACIONES-ACUMULATIVAS.md').read_text()
    original, manual = re.findall(r'```markdown\n(.*?)\n```', exam, re.S)[:2]
    changed = re.findall(r'```markdown\n(.*?)\n```', solution, re.S)[0]
    fixed = re.sub(r'(?m)^\[Consultar el horario\]\([^\n]+\)$', changed, original)
    expected = 'Horario'
    assert not check_destination(original, manual, expected)
    assert check_destination(fixed, manual, expected)
    assert not check_destination(fixed.replace('#horario', '#préstamos'), manual, expected)
    assert not check_destination(fixed.replace('#horario', ''), manual, expected)
    assert not check_destination(fixed.replace('docs/manual.md', 'manual.md'), manual, expected)
    renamed = manual.replace('## Horario', '## Horario de biblioteca')
    assert not check_destination(fixed, renamed, 'Horario de biblioteca')
    assert check_destination(fixed.replace('#horario', '#horario-de-biblioteca'), renamed, 'Horario de biblioteca')
    with tempfile.TemporaryDirectory() as d:
        wd = Path(d)
        subprocess.run(['git', 'init', '-q', '-b', 'main', str(wd)], check=True)
        git(wd, 'config', 'user.name', 'Practica ficticia')
        git(wd, 'config', 'user.email', 'practica@example.invalid')
        (wd / 'docs').mkdir()
        (wd / 'README.md').write_text(original + '\n')
        (wd / 'docs/manual.md').write_text(manual + '\n')
        git(wd, 'add', '--', 'README.md', 'docs/manual.md')
        git(wd, 'commit', '-qm', 'Maqueta A')
        git(wd, 'switch', '-qc', 'reparar-armonia')
        (wd / 'README.md').write_text(fixed + '\n')
        git(wd, 'add', '--', 'README.md')
        git(wd, 'commit', '-qm', 'Corrige referencia')
        assert git(wd, 'diff', '--name-only', 'main', 'HEAD').strip() == 'README.md'
        before = git(wd, 'show', 'main:README.md')
        after = git(wd, 'show', 'HEAD:README.md')
        source = git(wd, 'show', 'HEAD:docs/manual.md')
        assert not check_destination(before, source, expected)
        assert check_destination(after, source, expected)
        assert git(wd, 'show', 'main:docs/manual.md') == source
    return 7, 4


if __name__ == '__main__':
    print('Módulos con destino, retorno, refuerzo, rúbrica y continuidad:', module_checks())
    print('Casos de enlace (5 rechazos, 2 aceptaciones) y comprobaciones Git:', markdown_checks())
    print('Sin prueba de renderización en GitHub ni evaluación de estudiantes.')
