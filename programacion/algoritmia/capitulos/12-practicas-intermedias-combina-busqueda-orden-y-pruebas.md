# 12 · Prácticas intermedias: combina búsqueda, orden y pruebas

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](11-practicas-faciles-comprueba-pasos-y-resultados.md) · Siguiente: capítulo 13 en el [Plan Maestro](../PLAN-MAESTRO.md)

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

[Siguiente: Prácticas difíciles: diseña y defiende una solución completa](13-practicas-dificiles-disena-y-defiende-una-solucion-completa.md)
