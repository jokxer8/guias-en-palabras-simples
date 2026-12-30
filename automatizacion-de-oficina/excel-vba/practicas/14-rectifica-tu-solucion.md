# Rectifica tu solución · capítulo 14

[← Capítulo y enunciados](../capitulos/14-sql-local-depuracion-y-seguridad.md) · [Pistas](14-pistas.md)

Contrasta tu razonamiento después de resolver; corrige y repite con otro dato.

## Fácil

Lapiz: saldos 0 y 6 (2 filas); Regla: 1 (1 fila); Goma: ninguna (0 filas). Si omites el saldo cero, contarás solo una coincidencia de Lapiz: conserva ambas filas. Compara el contador con el número de filas devueltas, no con la suma de existencias.

Reintenta sin mirar: tabla Cable/0, Cable/9 y Pinza/2; consulta Cable y Tornillo. Justifica por qué uno tiene coincidencias aunque aparezca un cero.

## Intermedia

Pan 0,3 (2); Sal 1 (1); D'Ana (0); parámetro posicional. Un filtro de saldo mayor a cero pierde Pan/0.

Reintenta sin mirar: tabla A'B/0, A'B/7 y C/3; consulta A'B y C. Conserva el SQL fijo y describe el orden y las filas.

## Difícil

D'Ana 0,5 (2); Sol 2 (1); Ausente (0). Fallo de conexión es error, no consulta exitosa vacía. Mantén SQL fijo y limpieza tras error.

Reintenta sin mirar: copia ausente frente a copia presente con una fila Tuerca/0; consulta Tornillo en ambas y Tuerca en la copia presente. Señala cuál estado es error, cuál ausencia y cuál éxito.

## Repasos individuales

- **24 h:** A: 0,1 (2); B (0).

- **7 días:** 0,2 (2), texto no rompe SQL.

- **30 días:** Archivo ausente: mensaje previo o error de apertura; presencia y ausencia del nombre: ejecución correcta con cero filas.

Registra ayuda y autonomía 0–4. Una traza no equivale a una ejecución.
