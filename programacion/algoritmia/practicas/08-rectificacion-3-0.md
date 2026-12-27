# Rectifica los retos del capítulo 08

[Volver al capítulo](../capitulos/08-prueba-la-busqueda-binaria-con-datos-ordenados.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** centro 2; índice 2..

**Razón y comprobación:** `piso` baja al entero inferior; `≤` permite mirar intervalo unitario; `centro+1` excluye lo examinado; `-1` indica ausencia al contar desde cero. Si tu resultado difiere, localiza la primera decisión distinta. Si la búsqueda no termina, comprueba que el intervalo disminuye en cada paso.

## Intermedia · transfiere

**Resultado:** 8 devuelve −1; 20 índice 4; vacío −1..

**Razón y comprobación:** `piso` baja al entero inferior; `≤` permite mirar intervalo unitario; `centro+1` excluye lo examinado; `-1` indica ausencia al contar desde cero. Si tu resultado difiere, localiza la primera decisión distinta. Si la búsqueda no termina, comprueba que el intervalo disminuye en cada paso.

## Difícil · decide

**Resultado:** lineal sobre original o ordenar copia y aclarar que índice pertenece a copia..

**Razón y comprobación:** `piso` baja al entero inferior; `≤` permite mirar intervalo unitario; `centro+1` excluye lo examinado; `-1` indica ausencia al contar desde cero. Si tu resultado difiere, localiza la primera decisión distinta. Si la búsqueda no termina, comprueba que el intervalo disminuye en cada paso.
