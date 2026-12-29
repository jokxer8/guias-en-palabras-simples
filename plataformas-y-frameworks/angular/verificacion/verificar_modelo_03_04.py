"""Contrastes documentales de estado/identidad sobre ejemplos literales. NO ejecuta Angular."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
src03 = (ROOT / 'capitulos/03-estado-datos-y-eventos.md').read_text()
src04 = (ROOT / 'capitulos/04-condiciones-listas-e-identidad.md').read_text()
ev = (ROOT / 'practicas/EVALUACIONES-RECTIFICACION.md').read_text()
n = 0

def check(ok):
    global n
    assert ok
    n += 1

def model_count(code, prop, clicks):
    value = int(re.search(rf'{prop} = signal\((\d+)\)', code)[1])
    operand = re.search(rf'this\.{prop}\.set\(([^;]+)\);', code)[1]
    assert f'[disabled]="{prop}() === 0"' in code
    trace = [value]
    for _ in range(clicks):
        if value != 0:
            if operand == f'this.{prop}() - 1':
                value -= 1
            else:
                value = int(operand)
        trace.append(value)
    return trace

def model_lists(code, prop, item):
    states = [[]]
    for records in re.findall(rf'this\.{prop}\.set\(\[(.*?)\]\);', code):
        states.append([(int(i), name) for i, name in re.findall(r"id: (\d+), nombre: '([^']+)'", records)])
    limit = int(re.search(rf'@if \({prop}\(\)\.length === (\d+)\)', code)[1])
    key = re.search(rf'@for \({item} of {prop}\(\); track ([^)]*)\)', code)[1]
    keys = [[i if key == f'{item}.id' else j if key == '$index' else name for j, (i,name) in enumerate(state)] for state in states]
    return [len(x)==limit for x in states], keys

def contrast(counter, prop, expected, clicks, constant):
    check(model_count(counter,prop,clicks) == expected)
    mutant = counter.replace(f'this.{prop}() - 1',str(constant),1)
    check(model_count(mutant,prop,clicks) != expected)
    check(model_count(mutant.replace(f'{prop}.set({constant})',f'{prop}.set(this.{prop}() - 1)',1),prop,clicks)==expected)

def contrast_list(code, prop, item, ids):
    expect = ([True,False,False,True],[[],ids,ids[::-1],[]])
    check(model_lists(code,prop,item)==expect)
    changed = code.replace(f'track {item}.id','track $index',1)
    check(model_lists(changed,prop,item)!=expect)
    check(model_lists(changed.replace('track $index',f'track {item}.id',1),prop,item)==expect)
    changed = code.replace(f'track {item}.id',f'track {item}.nombre',1)
    _, keys = model_lists(changed,prop,item)
    check(len(set(keys[1])) != len(keys[1]))
    changed = code.replace(f'{prop}().length === 0',f'{prop}().length === 1',1)
    check(model_lists(changed,prop,item)!=expect)
    check(model_lists(changed.replace(f'{prop}().length === 1',f'{prop}().length === 0',1),prop,item)==expect)

def literal(s):
    return re.search(r'```typescript\n(.*?)\n```', s,re.S)[1]

contrast(literal(src03),'turnos',[3,2,1,0,0],4,1)
contrast_list(literal(src04),'cajas','caja',[7,4])
contrast(literal(ev),'permisos',[3,2,1,0,0],4,2)
contrast_list(literal(ev),'puestos','puesto',[25,9])
print(f'{n}/{n} contrastes del modelo documental: no Angular ni compilador TS.')
