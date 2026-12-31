# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1

**Módulo 1 · Registro ficticio de visitas**
**Resolución razonada:** Importe 300; fecha 2027-03-01 con formato ISO. Define PK, NOT NULL y CHECK; secuencia produce dos IDs distintos, no prometas correlatividad. Cantidad cero válida, negativa inválida; ID repetido viola PK y actividad NULL viola NOT NULL. Verifica dos filas válidas.

**Por qué una respuesta incompleta no debe pasar:** Si CHECK exige >0, rechaza el caso válido de cero; si falta restricción, acepta -1; si falta PK, permite repetir ID; si falta NOT NULL, actividad ausente no se rechaza. No basta comprobar dos inserciones válidas.

**Repetición independiente:** Variante: dos filas 2027-04-01 (Danza,2) y (Lectura,0), importe 3×40; fecha 2027-03-30+2. Ejecuta pruebas independientes de -1, ID duplicado y NULL.

[Regresa al módulo 1](EVALUACIONES.md#módulo-1) · [Repasa el capítulo 04](../capitulos/04-tablas-claves-restricciones-y-secuencias.md).

## Módulo 2

**Módulo 2 · Registro de inscripciones a clubes**
**Resolución razonada:** INNER 4 filas, LEFT 5 (Lectura sin inscripción), Arte total22, promedio22/3, Debate 4. Ventana conserva detalle y ordena por cupos/ID (Arte 101,104,102). Tras rollback a marca quedan 101=9,102=6; rollback total restaura 101=8,102=6. Bloque PL/SQL calcula subtotal 12 y total 14; no crea tabla.

**Por qué una respuesta incompleta no debe pasar:** Un JOIN interno pierde Lectura; ordenar por cupos sin ID no garantiza desempate; agrupar detalle elimina filas. Si se usa rollback total en lugar de SAVEPOINT, se pierde cambio anterior. Confirma subtotal12 y total14 separados en PL/SQL.

**Repetición independiente:** Variante: clubes 4 Arte,5 Cine,6 Teatro; inscripciones 201/4/5,202/4/5,203/6/3. Tabla transaccional 201=5,202=5: suma 2 a 201, marca, borra 202, revierte parcial y total; bloque 2 mesas de 5 más 1.

[Regresa al módulo 2](EVALUACIONES.md#módulo-2) · [Repasa el capítulo 08](../capitulos/08-bloques-plsql-y-variables.md).

## Módulo 3

Suma 15 (4+7+4); no 3 ni 4+4, porque el 7 interior cumple. Función devuelve 24 y42; +3 produce 27 y45. Procedimiento consume el resultado en lugar de reemplazar RETURN. Cursor IDs 41 y42; colección COUNT 2, elementos 41,42. Filtro >=9 da COUNT 0. Regalos 51=0;52=TOO_MANY_ROWS;53=NO_DATA_FOUND. La firma pública de función saldo(id NUMBER) RETURN NUMBER y procedimiento mostrar(valor NUMBER) expresa contrato, cuerpo implementa consulta y preserva otra excepción (RAISE). Cambiar >= por > pierde 41; usar igualdad pierde 42; contar en vez de sumar pierde el valor interior; devolver cero ante todas las excepciones oculta duplicidad y ausencia.

24 h: 13 y33. 7 días: 62,63; luego ninguna, COUNT 0. 30 días: 0, ambigüedad, ausencia; no los conviertas en cero. Reintento suma 12 (3+6+3), costos 26 y50; 81,82, luego vacío; 91=0,92=ambiguo,93=ausente.

[Regresa al módulo 3](EVALUACIONES.md#módulo-3) · [Repasa el capítulo 12](../capitulos/12-excepciones-registros-de-error-y-paquetes.md).


## Módulo 4

- -1 rechazado; 0 y8 aceptados. SELECT index_name, table_name FROM user_indexes WHERE table_name='INVENTARIO'; no inventar índices devueltos. 59 A; 60,78,119 B. El límite superior excluye igualdad.
- DECLARE total NUMBER; BEGIN EXECUTE IMMEDIATE 'SELECT :n * :p FROM dual' INTO total USING 4,9; DBMS_OUTPUT.PUT_LINE(total); END; salida esperada 36; con 0 da 0, no ausencia de fila.
- La identidad es OPERADOR; CATALOGO es esquema de resolución. Destino REMOTO se rechaza mientras no esté registrado y autorizado; no crear enlace ni pedir privilegios amplios.
- Importación rechazada: 51 falta,52 sobra, PK ausente. Requerir mismo inventario de IDs y valores, metadatos, consulta y permisos en destino aislado. Exportar no prueba restaurar. Si se comprueba solo conteo se acepta el mutante; restaurar regla de comparación de identidades y definición y repetir.

**Recuperación:** 24 h: -2 no,0/3 sí; 19 A,20 B. 7 días: 36 y0; identidad A, esquema B. 30 días: IDs/valores correctos, PK no acreditada, no cerrar recuperación.

**Nueva oportunidad:** -3 no,0 y4 sí; USER_INDEXES con PRODUCTOS; 39 A,40/50 B; 35 y0; identidad LECTOR; rechazar destino desconocido; falta 8, sobra 9 y PK ausente. Registra entorno, ayuda y comparación, no nota por resultados sin motor.

[Volver al módulo 4](EVALUACIONES.md#módulo-4) · [Reforzar desde el capítulo 13](../capitulos/13-objetos-jerarquias-y-disparadores.md)
