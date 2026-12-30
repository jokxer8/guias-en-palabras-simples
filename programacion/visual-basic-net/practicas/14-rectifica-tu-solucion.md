# Rectifica tu solución · capítulo 14

[← Capítulo y enunciados](../capitulos/14-hilos-tareas-y-progreso.md) · [Pistas](14-pistas.md)

Contrasta tu razonamiento después de resolver; corrige y repite con otro dato.

## Fácil

0/3 → 1/3 → 2/3 → 3/3 → Terminado; botón falso durante trabajo y verdadero al cerrar. No afirmar frecuencia exacta de repintado.

Reintenta sin mirar: cambia un dato válido por uno inválido o ausente y justifica el resultado.

## Intermedia

0/4,1/4,2/4,Falló: Ensayo; botón verdadero. Publicar 3/4 antes de hacer la etapa daría progreso falso.

Reintenta sin mirar: cambia un dato válido por uno inválido o ausente y justifica el resultado.

## Difícil

Sleep bloquea la interfaz; sustituye por Await Task.Delay. Coloca habilitación en Finally y éxito solo tras todas las etapas. Ante fallo en 2 no hay 2/3 ni Terminado; también habilita.

Reintenta sin mirar: cambia un dato válido por uno inválido o ausente y justifica el resultado.

## Repasos individuales

- **24 h:** 0/2,1/2,2/2,Terminado; false hasta finalizar, true después.

- **7 días:** 0/5, Falló: Ensayo; true; no 1/5.

- **30 días:** 0/4 hasta 3/4, fallo y true; mover éxito a Finally ocultaría el error.

Registra ayuda y autonomía 0–4. Una traza no equivale a una ejecución.
