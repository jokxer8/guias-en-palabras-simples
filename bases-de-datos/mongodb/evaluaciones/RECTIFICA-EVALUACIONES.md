# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1

**Módulo 1 · Colección de material de arte**
**Resolución razonada:** Primera consulta devuelve 11 y 12 (Papel/Pincel), 13 excluida por ambos criterios y 14 por stock; 15 por límite superior y 16 por prestado. Proyecta con _id:0. $inc:-1 sobre ID 11 deja 3, sigue en filtro; los otros cinco intactos. matchedCount y modifiedCount esperados 1; total 6.

**Por qué una respuesta incompleta no debe pasar:** Una condición $gt:1 excluye 12 (1); quitar límite superior incluye 15 (6); quitar filtro prestado incluye 16 (2). Un update con filtro vacío es inadmisible y debe detectarse comparando todos los documentos antes/después.

**Repetición independiente:** Variante: 21/Tela/1/false,22/Papel/5/false,23/Tinta/6/false,24/Lápiz/0/false,25/Brocha/3/true; cambia 22 a 4 y comprueba rango.

[Regresa al módulo 1](EVALUACIONES.md#módulo-1) · [Repasa el capítulo 04](../capitulos/04-actualiza-documentos-con-operadores.md).

## Módulo 2

**Módulo 2 · Informe de reservas de salas**
**Resolución razonada:** El nuevo ID se inserta primero, después coincide y cambia cupo a 2, sin cambiar sala. Norte 6/2, Sur 5/2; pendiente no cuenta. Metadatos describen colección, no prueban relación. Comparar mismas filas antes/después de índice; métricas dependen de motor. Borrar nueva deja Sur 3/1, original intacto, total 4.

**Por qué una respuesta incompleta no debe pasar:** Si se usa $set para sala, la repetición podría cambiar ID15 a Este, contradiciendo requisito. Sin filtrar confirmada, Sur suma13 y número3. Índice no cambia resultado. deleteOne sin identificar ID es inadmisible; comprobar que 11–14 siguen intactos.

**Repetición independiente:** Variante: reservas 21/Oeste/2/true,22/Este/4/true,23/Este/9/false; nueva 24/Oeste/1/true, luego cupo3 y $setOnInsert Norte. Agrega, compara y elimina solo 24.

[Regresa al módulo 2](EVALUACIONES.md#módulo-2) · [Repasa el capítulo 08](../capitulos/08-indices-y-planes-de-consulta.md).

## Módulo 3

Lote ordenado: 61/original,62/nuevo; no ordenado añade 63/final, original no cambia. Ambos informan error; en modo ordenado no se intentó 63. Geo: correcto 71, invertido 72, una fila en ambos. Aplicación 81→0,82→5,83→ausente, fallo→no disponible. B,C 2/3 pueden elegir, B solo 1/3 no; añadir réplicas no garantiza recuperar estado previo. Necesitas respaldo histórico comprobado. El caso duplicado distingue parar de revertir; identidad geográfica distingue conteos iguales; cero distingue ausencia; el segundo escenario de votación detecta aceptar sin mayoría.

24 h: ordenado 91,92; no ordenado 91,92,93. 7 días: 0,3,ausente,error; interior 96. 30 días: 1/3 sin elección; más almacenamiento no garantiza mayoría ni recuperación; dos identidades, seis copias antes del borrado. Reintento: 101,102 frente a 101,102,103; correcto 111 invertido 112; 0,8,ausente,error; C solo no elige.

[Regresa al módulo 3](EVALUACIONES.md#módulo-3) · [Repasa el capítulo 12](../capitulos/12-replica-particion-y-disponibilidad.md).

## Módulo 4

Operador consulta permitida, escritura denegada (autorización); editor escritura permitida en archivo_lab, lectura fuera denegada (alcance); certificado no confiable detiene sesión en TLS. Primer destino: falta 52, sobra 53; segundo: mismos IDs, pero 52 es texto en vez de número. Ambos se rechazan; índices, metadatos y consultas siguen sin comprobar. Confirmar ruta compatible y FCV, preservar copia coherente, restaurar y verificar en instancia aislada, probar actualización aislada y repetir controles. No tocar producción sin autorización. Aceptar por conteo o por identidad sin tipo no supera los criterios.

24 h: escritura no autorizada, lectura permitida. 7 días: falta 72, sobra 73. 30 días: confirmar compatibilidad, probar restauración, probar actualización aislada. Reintento: lectura y escritura en B permitidas; C denegada; identidad inválida bloquea autenticación. 82 difiere en tipo; repetir verificación de metadatos y orden seguro anterior.

[Regresa al módulo 4](EVALUACIONES.md#módulo-4) · [Repasa el capítulo 14](../capitulos/14-copia-restauracion-y-actualizacion.md).
