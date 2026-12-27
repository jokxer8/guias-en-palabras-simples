# Rectifica los retos del capítulo 10

[Volver al capítulo](../capitulos/10-elige-una-estrategia.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** sí, lineal; no requiere preparación..

**Razón y comprobación:** `sorted` crea copia; `in` comprueba existencia; `bisect_left` halla una posición de inserción, no confirma igualdad. El `and` corto evita consultar índice fuera de rango. Python opcional: consulta su guía si necesitas ejecutar. Si tu resultado difiere, localiza la primera decisión distinta. Si difieren las consultas, comprueba si la copia representa los datos vigentes.

## Intermedia · transfiere

**Resultado:** considerar copia ordenada para repetidas; una sola lineal; medir preparación..

**Razón y comprobación:** `sorted` crea copia; `in` comprueba existencia; `bisect_left` halla una posición de inserción, no confirma igualdad. El `and` corto evita consultar índice fuera de rango. Python opcional: consulta su guía si necesitas ejecutar. Si tu resultado difiere, localiza la primera decisión distinta. Si difieren las consultas, comprueba si la copia representa los datos vigentes.

## Difícil · decide

**Resultado:** índice 3 fuera del rango; comprobar índice menor que longitud y dato igual..

**Razón y comprobación:** `sorted` crea copia; `in` comprueba existencia; `bisect_left` halla una posición de inserción, no confirma igualdad. El `and` corto evita consultar índice fuera de rango. Python opcional: consulta su guía si necesitas ejecutar. Si tu resultado difiere, localiza la primera decisión distinta. Si difieren las consultas, comprueba si la copia representa los datos vigentes.
