# Rectifica tu solución · capítulo 13

[← Capítulo y enunciados](../capitulos/13-automatizacion-entre-aplicaciones-y-binding.md) · [Pistas](13-pistas.md)

Contrasta tu razonamiento después de resolver; corrige y repite con otro dato.

## Fácil

doc.Content.Text queda Entrega: 7; Close 0 lo descarta; Quit 0 termina app propia; no crear archivo.

Reintenta sin mirar: cambia un dato válido por uno inválido o ausente y justifica el resultado.

## Intermedia

As Word.Application exige referencia y permite comprobación de miembros; As Object se resuelve al ejecutar. Ambos pueden escribir Lista: 4 si entorno compatible.

Reintenta sin mirar: cambia un dato válido por uno inválido o ausente y justifica el resultado.

## Difícil

Si solo app existe, no llamar doc.Close; app.Quit 0 solo sobre instancia propia. Si creación de app falla, ninguna referencia es válida. No tocar Word ajeno.

Reintenta sin mirar: cambia un dato válido por uno inválido o ausente y justifica el resultado.

## Repasos individuales

- **24 h:** Nota A: 0, sin archivo después de cerrar.

- **7 días:** Temprano puede no compilar sin referencia; tardío falla al crear si la aplicación no está disponible.

- **30 días:** No garantiza ownership; usa instancia nueva y libera solo referencias propias.

Registra ayuda y autonomía 0–4. Una traza no equivale a una ejecución.
