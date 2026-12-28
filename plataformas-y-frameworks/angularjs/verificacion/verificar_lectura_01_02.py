"""Contrapruebas documentales de los fragmentos; NO implementa AngularJS."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
chapter = (root / "capitulos/02-relaciona-modulos-controladores-y-vistas.md").read_text()
evaluation = (root / "practicas/EVALUACIONES-ACUMULATIVAS.md").read_text()
jss = re.findall(r"~~~javascript\n(.*?)\n~~~", chapter, re.S)
htmls = re.findall(r"~~~html\n(.*?)\n~~~", chapter, re.S)
ev_js = re.search(r"~~~javascript\n(.*?)\n~~~", evaluation, re.S)[1]
ev_html = re.search(r"~~~html\n(.*?)\n~~~", evaluation, re.S)[1]
# Examina solamente los nombres literales enseñados, no ejecuta JS ni un compilador AngularJS.
def trace(html, js):
    module = re.findall(r"angular\.module\('([^']+)', \[\]\)", js)
    controller = re.search(r"app\.controller\('([^']+)'", js)[1]
    assignment = dict(re.findall(r"\$scope\.(\w+) = '([^']+)';", js))
    requested_module = re.search(r'ng-app="([^"]+)"', html)[1]
    requested_controller = re.search(r'ng-controller="([^"]+)"', html)[1]
    field = re.search(r'\{\{(\w+)\}\}', html)[1]
    if not module or requested_module != module[0]:
        return "módulo no coincide"
    if len(module) != 1:
        return "registro reemplazado (modelo del caso)"
    if requested_controller != controller:
        return "controlador no coincide"
    return assignment.get(field, "propiedad ausente")

cases = 0
def check(actual, expected):
    global cases
    assert actual == expected, (actual, expected)
    cases += 1

# Ejemplo tal como aparece, cambio de valor, mutantes de nombre/módulo y restauración.
check(trace(htmls[0], jss[0]), "Norte")
check(trace(htmls[0], jss[0].replace("'Norte'", "'Sur'")), "Sur")
check(trace(htmls[0].replace("{{zona}}", "{{sector}}"), jss[0]), "propiedad ausente")
check(trace(htmls[0].replace('ng-app="almacen"', 'ng-app="otro"'), jss[0]), "módulo no coincide")
check(trace(htmls[0], jss[0]), "Norte")

# Práctica intermedia literal: se corrige solo nombre de propiedad.
mesa = re.search(r'`(<div ng-app="taller".*?</div></div>)`', chapter)[1]
check(trace(mesa, jss[1]), "propiedad ausente")
check(trace(mesa, jss[1].replace("$scope.numero", "$scope.mesa")), "5")
check(trace(mesa, jss[1].replace("$scope.numero", "$scope.mesa").replace("'5'", "'9'")), "9")

# Práctica difícil: la ficha B falla aunque la propiedad exista.
first, second = htmls[1].split("<!-- Ficha B -->")
check(trace(first, jss[2]), "C4")
check(trace(second, jss[2]), "módulo no coincide")
check(trace(second.replace('ng-app="bodega"', 'ng-app="archivo"'), jss[2]), "C4")
check(trace(second.replace('ng-app="bodega"', 'ng-app="archivo"'), jss[2].replace("'C4'", "'T7'")), "T7")

# Evaluación independiente: nombre distinto, dos valores, segunda creación y restauración.
check(trace(ev_html, ev_js), "propiedad ausente")
repaired = ev_js.replace("$scope.sector", "$scope.area")
check(trace(ev_html, repaired), "Sur")
check(trace(ev_html, repaired.replace("'Sur'", "'Oeste'")), "Oeste")
check(trace(ev_html, repaired + "\nangular.module('puestos', []);"), "registro reemplazado (modelo del caso)")
check(trace(ev_html, repaired), "Sur")
print(f"{cases} contrastes documentales de nombres y datos. NO es ejecución de AngularJS.")
