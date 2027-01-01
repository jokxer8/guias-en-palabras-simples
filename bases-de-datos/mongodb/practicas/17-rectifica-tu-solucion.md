# 17 · Rectifica tu solución

[Regresa al enunciado](../capitulos/17-practica-avanzada-recuperacion-y-permisos.md)

Estas respuestas son expectativas de diseño, no resultados del motor.

## Fácil

A rechazo: 23 falta, 25 sobra; B rechazo: 22 texto en vez de número. C cumple inventario e índice indicados, aún no prueba permisos ni recuperación real. Si comparas solo cardinalidad, A y B pasan indebidamente. Corrige comparando ID, valor y tipo. Reintento: C pierde índice, queda pendiente la acreditación.

## Intermedia

Lector S,N,N; Operador S,S,N. Tras restauración verifica lectura permitida y escritura denegada para Lector además del acceso fuera de ámbito. Error: asumir que una escritura denegada acredita todas las políticas; verifica cada recurso. Reintento: si Operador obtiene read en privada_lab, la última celda cambia a S, no su permiso de actualización.

## Difícil

Inventario correcto para 08:00; 42 no está cubierto por ese corte. Índice pendiente y escritura de lector contradice mínimo privilegio; no declarar recuperación completa. Réplica disponible no cambia el dictamen. Reintento: revisa índice y deniega escritura en ensayo autorizado; todavía falta evidencia del dato posterior si se exige recuperar hasta 09:00.

## Recuperación después del intervalo

- Falta Q, sobra R; rechazo.
- Autorización de mínimo privilegio; lectura no acredita escritura denegada.
- Solo estado del corte de 10:00 si fue capturado/verificado; la réplica no acredita ID9 recuperable.

## Contraprueba de diseño

[Verificador de datos y decisiones](verificar_17.py), modelo independiente; no ejecuta el motor ni prueba permisos reales.
