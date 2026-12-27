"""Contraprueba de trazas de ordenamiento del capítulo 07 y módulo 2.

Reproduce en Python la comparación del pseudocódigo publicado. No ejecuta
un intérprete de pseudocódigo ni mide aprendizaje de estudiantes.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER = next((ROOT / 'capitulos').glob('07-*.md'))
TEXT = CHAPTER.read_text()
EVAL = (ROOT / 'EVALUACION-ACUMULATIVA.md').read_text()
assert 'SI datos[j - 1] ≤ actual:' in TEXT
assert 'SI datos[j - 1] < actual:' in TEXT
assert '[3b,2,3a,1]' in TEXT and '[2b,2a]' in TEXT
assert '9b la primera' in EVAL and '9a la segunda' in EVAL


def value(label):
    return int(label.rstrip('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'))


def insert(source, variant='correct'):
    result = list(source)
    for i in range(1, len(result)):
        actual = result[i]
        j = i
        while j > 0:
            previous = result[j - 1]
            if variant == 'strict':
                stop = value(previous) < value(actual)
            elif variant == 'letter':
                stop = (value(previous), previous) <= (value(actual), actual)
            else:
                stop = value(previous) <= value(actual)
            if stop:
                break
            result[j] = previous
            j -= 1
        result[j] = actual
    return result


def main():
    cases = [
        (['3b', '2', '3a', '1'], ['1', '2', '3b', '3a']),
        (['2b', '2a'], ['2b', '2a']),
        (['9b', '3', '9a', '1', '4'], ['1', '3', '4', '9b', '9a']),
        (['3B', '3A', '1'], ['1', '3B', '3A']),
    ]
    for original, expected in cases:
        backup = original.copy()
        correct = insert(original)
        assert correct == expected
        assert original == backup
        assert sorted(correct) == sorted(original)
        for variant in ('strict', 'letter'):
            output = insert(original, variant)
            assert [value(x) for x in output] == [value(x) for x in expected]
            assert output != expected, (variant, original, output)
    # A test with no ties cannot detect either mutant.
    original = ['4', '2', '1']
    for variant in ('correct', 'strict', 'letter'):
        assert insert(original, variant) == ['1', '2', '4']
    print('4 casos con empates: correcto, original intacto y duplicados conservados;')
    print('8 detecciones de mutante (4 parada estricta, 4 desempate alfabético).')
    print('3 trazas sin empate: caso no discriminante, todas coinciden.')
    print('Reproducción de trazas en Python; no ejecución de pseudocódigo ni validación pedagógica.')


if __name__ == '__main__':
    main()
