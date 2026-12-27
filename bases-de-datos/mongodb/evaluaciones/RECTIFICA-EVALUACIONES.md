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
