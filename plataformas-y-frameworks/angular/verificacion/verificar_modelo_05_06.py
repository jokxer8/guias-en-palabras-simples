"""Lectura del código literal y contrastes de un modelo independiente, no ejecución Angular."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
count = 0

def literal(n):
    file = next((root / 'capitulos').glob(f'{n}-*.md'))
    return re.search(r'```typescript\n(.*?)\n```', file.read_text(), re.S)[1]

def check(ok):
    global count
    assert ok, f'Contraste {count+1}'
    count += 1

def cards(code, clicks):
    values = re.findall(r'\[nombre\]="\'([^\']+)\'" \(elegido\)="guardar\(([^)]+)\)"', code)
    initial = re.search(r"seleccion = signal\('([^']+)'\)", code)[1]
    emit = re.search(r'this.elegido.emit\((.*)\);', code)[1]
    target = re.search(r'this.seleccion.set\(([^)]+)\);', code)[1]
    trace = [initial]
    for index in clicks:
        name, receiver = values[index]
        sent = name if emit == 'this.nombre()' else emit.strip("'")
        received = sent if receiver == '$event' else receiver.strip("'")
        trace.append(received if target == 'valor' else target.strip("'"))
    return trace

def favorite(code, clicks):
    initial = re.search(r'favorito = signal\((true|false)\)', code)[1] == 'true'
    class_rule = re.search(r"'\[class.destacado\]': '([^']+)'", code)[1]
    attr_rule = re.search(r"'\[attr.aria-pressed\]': \"([^\"]+)\"", code)[1]
    toggle = re.search(r'this.favorito.set\((.*)\);', code)[1]
    assert '<button type="button" [appFavorito]="favorito()"' in code
    def state(v):
        styled = v if class_rule == 'appFavorito()' else class_rule == 'true'
        pressed = str(v).lower() if attr_rule == "appFavorito() ? 'true' : 'false'" else attr_rule.strip("'")
        return v, styled, pressed
    states = [state(initial)]
    for _ in range(clicks):
        initial = not initial if toggle == '!this.favorito()' else toggle == 'true'
        states.append(state(initial))
    return states

a = literal('05')
expected = ['Ninguna','Sur','Norte','Sur']
check(cards(a,[1,0,1]) == expected)
fixed = a.replace('emit(this.nombre())', "emit('Norte')")
check(cards(fixed,[1,0,1]) != expected)
check(cards(fixed.replace("emit('Norte')",'emit(this.nombre())'),[1,0,1]) == expected)
received = a.replace('guardar($event)"></app-tarjeta>\n<p>',"guardar('Norte')\"></app-tarjeta>\n<p>")
check(cards(received,[1,0,1]) != expected)
check(cards(received.replace("guardar('Norte')",'guardar($event)'),[1,0,1]) == expected)
check(cards(a.replace("'Sur'","'Costa'"),[1,0,1]) == ['Ninguna','Costa','Norte','Costa'])
bad = a.replace('set(valor)',"set('Norte')")
check(cards(bad,[1,0,1]) != expected)
check(cards(bad.replace("set('Norte')",'set(valor)'),[1,0,1]) == expected)
b = literal('06')
f,t = (False,False,'false'),(True,True,'true')
check(favorite(b,2)==[f,t,f])
check(favorite(b.replace('signal(false)','signal(true)'),2)==[t,f,t])
for original, mutant in [("'appFavorito()'","'true'"),("appFavorito() ? 'true' : 'false'","'true'"),('!this.favorito()','true')]:
    changed = b.replace(original,mutant,1)
    check(favorite(changed,2)!=[f,t,f])
    restored = changed.replace(mutant,original,1) if mutant != 'true' else b
    # Restorar vía la edición inversa en las expresiones concretas, no por ejecución Angular.
    if original == '!this.favorito()':
        restored = changed.replace('set(true)','set(!this.favorito())',1)
    check(favorite(restored,2)==[f,t,f])
check('>Favorito</button>' in b and 'button:focus-visible' in b)
print(f'{count}/{count} contrastes del modelo documental; no compilación TS, ejecución Angular, DOM ni teclado.')
