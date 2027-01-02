# Rectifica tu solución · 19 · Práctica avanzada: recuperación y permisos

[Regresa al enunciado](../capitulos/19-practica-avanzada-recuperacion-y-permisos.md) · [Pistas](19-pistas.md)

Consulta después de tu intento. Compara los criterios, corrige una decisión y repite con los datos nuevos.

## Fácil

A falta 14 y sobra 15; B altera NULL por 0 en ID 12; C pasa comparación de filas. Suma de importes no nulos y conteo son iguales en A/B/C, por lo que no separan los errores. El valor ausente expresa algo diferente de cero. Repite con 12/0 en origen y 12/NULL en copia: también se rechaza. Una tabla de diferencias o un informe comparando claves y valores es válido; no es suficiente contar filas.

## Intermedia

| Actor | Acción | Política | Observado | Dictamen |
|---|---|---|---|---|
| Lector | SELECT catalogo | Sí | Sí | Conforme |
| Lector | UPDATE catalogo | No | No | Conforme |
| Lector | SELECT costos | No | Sí | Exceso |
| Operador | SELECT catalogo | Sí | Sí | Conforme |
| Operador | UPDATE catalogo | Sí | No | Falta |
| Operador | SELECT costos | No | No | Conforme |

La corrección conceptual es retirar el permiso indebido de lector sobre costos y conceder solo la actualización requerida al operador, tras verificar todos sus privilegios y roles efectivos; no otorgar permisos globales. Repite las seis pruebas con cuentas y objetos desechables autorizados, conservando evidencia de rechazos. Si el lector tampoco puede consultar catalogo, identifica permiso faltante adicional. No se ejecutaron cambios.

## Difícil

Ambos destinos deben mantenerse como candidatos, no recuperación integral acreditada. La copia de 09:00 no contiene 33/6 de 09:40; no garantiza poder recuperar ese cambio. X coincide en filas, índice y log declarado, pero falta la verificación de la clave primaria y el lector tiene escritura inesperada. Y supera filas y metadatos, pero el error requiere diagnóstico; además se debe comprobar lectura y negativa de UPDATE con el rol previsto (no se informó resultado). Escribe una lista de datos al corte y diferencias, coteja ID/valor/tipo, definiciones y restricción con un dato duplicado de ensayo, verifica registro de importación, prueba positiva y negativa de roles. Conserva fuente y destino separados; no repitas sobre producción. Una recuperación física tiene alcance distinto. Si X supera la clave y la prueba negativa después de una rectificación autorizada, y su lectura positiva consta, supera los controles del ejercicio; no demuestra restauración física ni datos de las 09:40.

## Recuperación después del intervalo

- 24 h: ID 7 cambió NULL por 0; rechaza.
- 7 días: acceso a costos es exceso, revisa privilegio efectivo y prueba rechazo a costos y lectura permitida de catálogo.
- 30 días: coincide la fila conocida a las 08:00, no el alta de 09:00; no declarar recuperación completa sin llave, bitácora y permisos.

## Contraprueba de diseño

[Modelo independiente](verificar_modelo_19.py). Aserciones sobre fichas ficticias y casos mutantes; no ejecución del entorno específico, ni prueba de permisos o aplicaciones reales.
