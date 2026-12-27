# 12 · Prácticas intermedias: combina búsqueda, orden y pruebas

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-practicas-faciles-comprueba-pasos-y-resultados.md) · Siguiente: capítulo 13 en el [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras buscar, ordenar, contar y preservar.

Una copia ordenada no modifica el original; repetir un dato no equivale a identificar una sola ficha.

**Predice antes de comprobar:** Predice duplicados antes y después de ordenar y prueba lista vacía.

![Datos originales → copia ordenada → busca → comprueba](../assets/12-recorrido.svg)

## Antes de seguir

Copia la lista en papel dos veces: una representa el original y la otra la vista ordenada. Así podrás comprobar dos cosas distintas: que contar repetidos da el total correcto y que el método no mueve el original. Para comparar recorridos, separa el trabajo que haces una sola vez del que repites por cada consulta.

## ¿Por qué?
Una estrategia rápida no sirve si incumple la regla de entrega.

## ¿Para qué?
Elegir un método que respete duplicados y el orden original.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### A4 · Inventario con IDs repetidos
Guarda [7, 2, 7, 9, 4] sin modificarlo. Crea una copia ordenada. Devuelve cuántas veces aparecen 7, 5 y 2. Comprueba también con una lista vacía.

### A5 · ¿Preparar o recorrer?
Compara dos estrategias para averiguar si ocho IDs distintos existen: una consulta aislada y 100 consultas después de cargar un catálogo estable. No midas tiempo; explica qué operaciones se repiten.

## ¿Cuándo usarlo?
Cuando debes consultar un mismo conjunto varias veces.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md) · [Índice](README.md)

[Python: búsqueda por bisección](https://docs.python.org/es/3/library/bisect.html)

## Tres retos independientes

Para el catálogo cambiante, toma como dato inicial [A,C], copia la lista y luego inserta B en el original. Consulta B.

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Cuenta 3 en [3,2,3,8]. **Aceptación:** Registra todas las coincidencias y el conteo final sin confundir presencia con cantidad.

### Intermedia · transfiere

Copia [9,4,9,6], ordena sin mover original y cuenta 9,5,6. **Aceptación:** Presenta original y copia por separado, conserva sus elementos y anota el conteo de cada consulta.

### Difícil · decide

Un catálogo cambia tras cada consulta. Diseña política de búsqueda y explica prueba de copia obsoleta. **Aceptación:** Justifica una política ante catálogos cambiantes e incluye un caso que permita detectar una copia que ya no representa los datos.

**Diagnóstico:** Si los métodos no coinciden, verifica contrato: presencia, conteo o posición.

[Pistas graduales](../practicas/12-pistas-3-0.md) · [Rectifica tu solución](../practicas/12-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Cuenta 2 en [2,5,2,2].
- 7 días: Ordena copia [8,1,8,4], cuenta 8 y 7 y compara original.
- 30 días: Un catálogo [A,C] pasa a [A,B,C] después de copiarlo; decide cómo evitar que respuesta de B use copia obsoleta.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 13](13-practicas-dificiles-disena-y-defiende-una-solucion-completa.md).
