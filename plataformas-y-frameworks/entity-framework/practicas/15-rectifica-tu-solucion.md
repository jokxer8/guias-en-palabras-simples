# 15 · Rectifica tu solución

[Capítulo](../capitulos/15-practicas-intermedias.md) · [Pistas](15-pistas.md)

Conserva tu predicción antes de comparar. Anota error, causa, corrección, comprobación y autonomía.

## Fácil · Relaciones sin pérdida

<details>
<summary>Solución razonada y contraste</summary>

8→2; 9→0; 10→1; 99 inexistente. Fusionar Centro pierde identidad y unir solo coincidentes pierde 9. Repite hijo 45→9 y compara 2,1,1. Alternativa proyección Count por padre.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>

## Intermedia · Cancelación de movimientos

<details>
<summary>Solución razonada y contraste</summary>

Dentro (3,3), cancelación (8,3), confirmada (3,8). Sin transacción quedaría (3,3) tras fallo: error detectado por suma y lectura. Repite transferencia de 2: éxito (6,5), cancelación (8,3). Alternativa transacción explícita con una sola persistencia si respeta atomicidad.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>

## Difícil · Proyección y migración

<details>
<summary>Solución razonada y contraste</summary>

1→0,2→2,3→0. Inspecciona cambio de columna nullable, comprueba copia y rollback, descarta script que elimina Id. Proyección Count puede pedir menor conjunto y evitar consultas repetidas; medir con log solo con proveedor. Repite agregando ejemplar 11→3 y comprueba 0,2,1. Si cambia el conjunto, no compares rendimiento.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>
