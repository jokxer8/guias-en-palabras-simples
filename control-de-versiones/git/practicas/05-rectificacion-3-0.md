# Rectifica los retos del capítulo 05

[Volver al capítulo](../capitulos/05-integra-una-rama-y-comprueba-que-llego.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** base contiene nota y coincide commit..

**Razón y comprobación:** `merge --ff-only` solo avanza el puntero sin registro de fusión si destino es antecesor; `cat` lee texto en shell compatible. Si tu resultado difiere, localiza la primera decisión distinta. Si ff-only rechaza, no fuerces; comprueba rama/historia y cambios propios.

## Intermedia · transfiere

**Resultado:** ambos registros se conservan; comparación limpia..

**Razón y comprobación:** `merge --ff-only` solo avanza el puntero sin registro de fusión si destino es antecesor; `cat` lee texto en shell compatible. Si tu resultado difiere, localiza la primera decisión distinta. Si ff-only rechaza, no fuerces; comprueba rama/historia y cambios propios.

## Difícil · decide

**Resultado:** rechaza por divergencia; no usar fuerza; revisar historia y combinar según lección 09..

**Razón y comprobación:** `merge --ff-only` solo avanza el puntero sin registro de fusión si destino es antecesor; `cat` lee texto en shell compatible. Si tu resultado difiere, localiza la primera decisión distinta. Si ff-only rechaza, no fuerces; comprueba rama/historia y cambios propios.
