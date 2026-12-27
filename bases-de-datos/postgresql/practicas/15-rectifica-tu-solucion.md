# 15 · Rectifica tu solución

[Capítulo](../capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md) · [Pistas](15-pistas.md)

Repite la secuencia de creación, conexión y restauración del capítulo con nombres libres `bicicletas_final_origen` y `bicicletas_final_destino` y archivo `estaciones_final.dump`. Inserta `(11,'Museo',1), (12,'Parque',0), (13,'Puerto',5), (14,'Jardín',3)`. Ambos catálogos deben devolver 4 filas, 9 bicicletas. Ejecuta `SELECT id,nombre,bicicletas FROM estaciones WHERE bicicletas > 1 ORDER BY id;` en ambas bases: Puerto 5 y Jardín 3. La copia no restituye los propietarios ni privilegios por las opciones elegidas; los roles del clúster tampoco forman parte del volcado de una sola base. Para comprobar acceso, prepara un rol ficticio de lectura en laboratorio y usa las comprobaciones permitida y denegada del capítulo 10; no certifiques permisos si esa prueba no se hizo. Guarda las versiones, nombres de bases, comandos, salida, comparación fila a fila y errores.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** pg_dump -Fc -f archivo origen; pg_restore --list archivo.
- **Intermedia:** pg_restore --exit-on-error --no-owner --no-privileges -d destino archivo; 3 filas, suma5, nombres iguales.
- **Difícil:** Registra versiones, comandos sin secretos, resultado, filas ordenadas y permisos efectivos por separado; opciones no recuperan propiedad/ACL originales.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
