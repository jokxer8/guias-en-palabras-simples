# 15 · Rectifica tu solución

[Capítulo](../capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md) · [Pistas](15-pistas.md)

Repite la secuencia de creación, conexión y restauración del capítulo con nombres libres `bicicletas_final_origen` y `bicicletas_final_destino` y archivo `estaciones_final.dump`. Inserta `(11,'Museo',1), (12,'Parque',0), (13,'Puerto',5), (14,'Jardín',3)`. Ambos catálogos deben devolver 4 filas, 9 bicicletas. Ejecuta `SELECT id,nombre,bicicletas FROM estaciones WHERE bicicletas > 1 ORDER BY id;` en ambas bases: Puerto 5 y Jardín 3. La copia no restituye los propietarios ni privilegios por las opciones elegidas; los roles del clúster tampoco forman parte del volcado de una sola base. Para comprobar acceso, prepara un rol ficticio de lectura en laboratorio y usa las comprobaciones permitida y denegada del capítulo 10; no certifiques permisos si esa prueba no se hizo. Guarda las versiones, nombres de bases, comandos, salida, comparación fila a fila y errores.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.
