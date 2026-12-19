# 11 · Prácticas fáciles: comprueba pasos y resultados

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-elige-una-estrategia.md) · [Siguiente →](12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md)

![Lee los datos → predice el resultado → recorre los pasos](../assets/11-recorrido.svg)

## Antes de seguir

Antes de abrir las soluciones, prepara tres columnas: **dato leído**, **estado que llevas** y **decisión**. Recupera el acumulador del capítulo 03 (un valor que vas actualizando), la posición de la búsqueda del 06 y el tramo ordenado del 07. En cada reto, explica qué columna te permitió detectar el primer error.

## ¿Por qué?
Una tabla pequeña a mano ayuda a encontrar el primer paso donde te desvías.

## ¿Para qué?
Comprobar una regla antes de traducirla a código.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### A1 · Cuentas de una venta
Para precios [12, 8, 20], suma con un acumulador y aplica 5 de descuento si el total es como mínimo 40. Escribe entradas, pasos y salida; prueba también [39] y [41].

### A2 · Busca una ficha
En ["luz", "red", "sonido"], busca «red» y «video». Usa posiciones desde cero y cuenta comparaciones.

### A3 · Ordena y compara
Inserta los valores de [8, 3, 5, 9, 1] para ordenarlos; luego busca 8 con búsqueda binaria y compara con la búsqueda lineal en la lista ordenada. Cuenta solo elementos examinados.

## ¿Cuándo usarlo?
Cuando conoces los conceptos, pero todavía no puedes explicar cómo salió un resultado.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md) · [Índice](README.md)

[Python: búsqueda por bisección](https://docs.python.org/es/3/library/bisect.html)
