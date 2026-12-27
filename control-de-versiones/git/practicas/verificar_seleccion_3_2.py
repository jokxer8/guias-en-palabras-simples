"""Contraprueba real en Git local desechable del repaso 30 días del capítulo 02."""
from pathlib import Path
import subprocess
import tempfile

CAP = Path(__file__).resolve().parent.parent / 'capitulos/02-compara-tus-cambios.md'
text = CAP.read_text()
assert '«Materiales»' in text and '«Libro»' in text and '«Goma»' in text


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True)


def run_variant(include_pending=False):
    with tempfile.TemporaryDirectory() as d:
        repo = Path(d)
        git(repo, 'init', '-q', '-b', 'main')
        git(repo, 'config', 'user.name', 'Dato ficticio')
        git(repo, 'config', 'user.email', 'dato@example.invalid')
        file = repo / 'tareas.txt'
        file.write_text('Materiales\n')
        git(repo, 'add', '--', file.name)
        git(repo, 'commit', '-qm', 'Base')
        file.write_text('Materiales\nLibro\n')
        git(repo, 'add', '--', file.name)
        file.write_text('Materiales\nLibro\nGoma\n')
        normal = git(repo, 'diff', '--', file.name)
        selected = git(repo, 'diff', '--staged', '--', file.name)
        assert '+Goma\n' in normal and '+Libro\n' in selected
        assert '+Goma\n' not in selected and '+Libro\n' not in normal
        if include_pending:
            git(repo, 'add', '--', file.name)
        git(repo, 'commit', '-qm', 'Registra Libro')
        actual = git(repo, 'show', 'HEAD:tareas.txt')
        remaining = git(repo, 'diff', '--', file.name)
        return actual, remaining


if __name__ == '__main__':
    result, remaining = run_variant()
    assert result == 'Materiales\nLibro\n' and '+Goma\n' in remaining
    mutant, pending = run_variant(include_pending=True)
    assert mutant != result and 'Goma\n' in mutant and not pending
    print('Git local:', subprocess.check_output(['git', '--version'], text=True).strip())
    print('2 ejecuciones completas: selección correcta conserva Goma pendiente; segundo add detectado.')
