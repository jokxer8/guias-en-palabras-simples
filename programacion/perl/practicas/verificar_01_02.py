"""Ejecuta ejemplos literales de Perl 01–02 y evaluación en archivos desechables."""
import re
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
def blocks(path):
    return re.findall(r'~~~perl\n(.*?)\n~~~', path.read_text(), re.S)
def check(code, expected):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / 'caso.pl'
        p.write_text(code+'\n')
        result = subprocess.run(['perl', p.name], cwd=d, capture_output=True, text=True, check=True)
        assert result.stdout == expected, (result.stdout, expected)
        assert not result.stderr, result.stderr
    print('OK', repr(expected))

a,b=[blocks(x)[0] for x in sorted((root/'capitulos').glob('0*.md'))]
check(a,'Paquete recibido\nMesa 4\n')
check(a.replace(r'recibido\n','recibido'),'Paquete recibidoMesa 4\n')
check(a,'Paquete recibido\nMesa 4\n')
check(b,'Total: 22\n')
check(b.replace('= 3;','= 2;'),'Total: 14\n')
check(b.replace(' * ',' + '),'Total: 9\n')
check(b,'Total: 22\n')
check(b.replace('= 3;','= 0;'),'Total: -2\n')
check(b.replace('"Total: $total\\n"',"'Total: $total'"),'Total: $total')
for i, expected in [(1,['Fila 8\n','Puerta abierta\nZona 2\n','Prestamo\nEntrega\n']),(2,['Costo: 28\n','Por grupo: 9\n','Saldo: 28\n'])]:
    samples=blocks(root/'practicas'/f'{i:02}-rectifica-tu-solucion.md')
    for code,result in zip(samples,expected,strict=True): check(code,result)
    if i==1:
        check(samples[1].replace(r'abierta\n','abierta'),'Puerta abiertaZona 2\n')
        lines=samples[2].splitlines()
        check('\n'.join(lines[::-1]),'Entrega\nPrestamo\n')
    else:
        check(samples[0].replace('= 4;','= 0;'),'Costo: 0\n')
        check(samples[1].replace('= 30;','= 18;'),'Por grupo: 6\n')
        check(samples[2].replace('= 10;','= 0;').replace('= 7;','= 25;'),'Saldo: 0\n')
e=blocks(root/'practicas/EVALUACIONES-RECTIFICACION.md')[0]
for n,good,bad in [(5,23,12),(0,3,7),(2,11,9)]:
    code=e.replace('= 5;',f'= {n};')
    check(code,f'Orden 6\nTotal: {good}\n')
    check(code.replace(' * ',' + '),f'Orden 6\nTotal: {bad}\n')
    check(code,f'Orden 6\nTotal: {good}\n')
group=blocks(root/'practicas/02-rectifica-tu-solucion.md')[1]
check(group.replace('($inicial + $extras)','$inicial + $extras'),'Por grupo: 31.5\n')
check(group,'Por grupo: 9\n')
for n,good in [(5,23),(0,3),(2,11)]:
    code=e.replace('= 5;',f'= {n};')
    check(code.replace('"Total: $total\\n"',"'Total: $total'"),'Orden 6\nTotal: $total')
    check(code,f'Orden 6\nTotal: {good}\n')
check(e.replace(r'6\n','6'),'Orden 6Total: 23\n')
check(e,'Orden 6\nTotal: 23\n')
