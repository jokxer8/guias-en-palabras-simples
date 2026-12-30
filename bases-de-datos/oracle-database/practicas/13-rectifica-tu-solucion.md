# 13 · Rectifica tu solución

[Regresa al enunciado](../capitulos/13-objetos-jerarquias-y-disparadores.md)

Expectativas razonadas; no son salidas de un motor. Contrasta antes de abrir el siguiente reto.

## Fácil

10:1, 11:2, 12:2, 13:3. PRIOR id identifica al padre; padre de cada hija coincide. Si 13 tiene nivel 2, revisa su enlace. Repite con hijo 14 de 13: nivel 4.

## Intermedia

Dos parejas distintas por valores, no tres; ninguna jerarquía automática. Una fila con identificador distinto puede conservar pareja repetida. Variante (1,2),(1,3),(1,2): dos parejas distintas.

## Difícil

Antes de cada fila insertada: -2 rechazado, 0 y 8 no rechazados por esta regla. CHECK(cantidad >= 0) y NOT NULL si ausencia se prohíbe. Reintenta -1,0,1; un mutante <= 0 falla en cero.

## Recuperación después del intervalo

- 24 h: 3:1, 4:2, 5:3.
- 7 días: No; requiere relación explícita.
- 30 días: -1 rechaza; 0 pasa; NULL es una regla distinta.

## Contraprueba de diseño

[Verificador de diseño compartido 13–14](verificar_13_14.py). Es un modelo de decisiones y datos ficticios, no ejecuta el motor. La comprobación positiva, el cambio de regla y su restauración deben distinguirse de una prueba del servicio real.
