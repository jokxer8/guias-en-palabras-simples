# 09 · Reutiliza consultas y lee JSON

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar

Dos fichas de un taller llevan detalles distintos. Una indica el banco de trabajo; la otra todavía no. Vas a poner esos detalles en JSON y a reutilizar la misma consulta para dos identificadores sin reescribir su texto.

Escribe las sentencias en el cliente MySQL de tu base de práctica, no directamente en PowerShell. Verifica primero la base seleccionada como en el capítulo 01.

### Las piezas que vas a usar

- **Documento y ruta JSON.** `JSON` es un tipo de columna para datos estructurados. En el documento, `{}` reúne campos, los dos puntos unen una clave a su valor y las comillas dobles marcan los nombres y textos del JSON. Las comillas simples exteriores convierten todo el documento en un valor que SQL puede insertar. En la ruta `$.banco`, `$` señala el documento raíz y el punto entra en el campo `banco`.
- **`JSON_EXTRACT`, `JSON_UNQUOTE` y `COALESCE`.** La primera función toma el valor JSON de la ruta; la segunda le quita las comillas de JSON a un texto; la tercera elige el primer valor que no sea `NULL`. Para una clave ausente, la lectura da `NULL` y el ejemplo muestra «sin banco».
- **Rutina.** Un procedimiento es una instrucción reutilizable con nombre. `CREATE PROCEDURE` lo define; `IN ficha_id INT` declara el dato entero de entrada. `CALL` lo usa con un ID. Como su cuerpo contiene un solo `SELECT`, no usamos `BEGIN … END` ni cambiamos el delimitador.
- **Consulta preparada.** `PREPARE … FROM` prepara el texto de una consulta; `?` reserva el lugar de un valor. `SET @ficha = 2` guarda ese valor en una variable de la sesión. `EXECUTE … USING` lo pasa a la consulta. `DEALLOCATE PREPARE` libera la consulta preparada al terminar.
- **Otros signos y palabras.** `AS banco` nombra una columna de salida. Las comas separan valores o argumentos, los paréntesis los agrupan y `;` termina cada orden. En `WHERE id = ?`, `=` compara, no modifica.

El texto que recibe `PREPARE` está entre comillas simples. Dentro de ese texto, dos comillas simples seguidas representan una comilla simple de la consulta que se prepara; así `''$.banco''` llega a la consulta como `'$.banco'`. No hagas eso para pegar datos que otros escribieron: pasa esos valores como parámetros.

## ¿Por qué?

Puedes separar el texto de una consulta de los valores que cambian. Eso hace más claro qué busca la aplicación y evita construir instrucciones uniendo a mano fragmentos de texto.

## ¿Para qué?

Distinguir dónde están guardados los detalles de una ficha, qué significa que falte uno y cómo pedir el mismo resultado con otro ID.

## ¿Cómo?

![Lee un campo JSON → Prepara una consulta → Cambia solo el valor](../assets/09-recorrido.svg)

1. Usa una base MySQL 8.4 de práctica nueva con permisos para crear y llamar un procedimiento. Crea las dos fichas. Antes de consultar, señala en cuál documento existe `banco`.
2. Llama el procedimiento con el ID 1. Prepara después la consulta equivalente para la sesión y ejecútala con el ID 2. Predice cuál debe mostrar la etiqueta de ausencia.

~~~sql
CREATE TABLE detalles_taller_09 (
  id INT PRIMARY KEY,
  datos JSON NOT NULL
);
INSERT INTO detalles_taller_09 (id, datos) VALUES
  (1, '{"banco":"B-4"}'),
  (2, '{"prioridad":"normal"}');
CREATE PROCEDURE ver_banco_09(IN ficha_id INT)
SELECT id, COALESCE(JSON_UNQUOTE(JSON_EXTRACT(datos, '$.banco')), 'sin banco') AS banco
FROM detalles_taller_09 WHERE id = ficha_id;
CALL ver_banco_09(1);
PREPARE ver_detalle_09 FROM
  'SELECT id, COALESCE(JSON_UNQUOTE(JSON_EXTRACT(datos, ''$.banco'')), ''sin banco'') AS banco FROM detalles_taller_09 WHERE id = ?';
SET @ficha = 2;
EXECUTE ver_detalle_09 USING @ficha;
DEALLOCATE PREPARE ver_detalle_09;
~~~

**Resultado esperado:** La llamada al procedimiento devuelve `1 | B-4`. La consulta preparada devuelve `2 | sin banco`.

**Si no coincide:** Si `CREATE PROCEDURE` indica falta de privilegios, no pidas permisos globales ni cambies el servidor. Usa un entorno de práctica que ya permita rutinas. El marcador `?` representa datos, no nombres de tablas o columnas.

## ¿Cuándo usarlo?

Usa JSON cuando algunos atributos no son fijos; para columnas que usas siempre, evalúa un tipo claro. Un disparador actúa por un cambio en una tabla; un evento, por tiempo. Aquí lees información a petición y no necesitas automatizar ninguna escritura.

## Practica y comprueba

Recupera la ficha 1 y luego la 2 con una sola consulta preparada. Antes de ejecutar, escribe cuál dato cambia y cuál parte de la instrucción no debe cambiar.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Validación:** Revisado con el manual oficial de MySQL 8.4. El resultado es el esperado por lectura del ejemplo; la ejecución en MySQL sigue pendiente.

[Tipo JSON (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/json.html) · [Procedimientos (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html) · [Consultas preparadas (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/sql-prepared-statements.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 30,33–35,37,39.

[← Anterior](08-consulta-un-catalogo-con-vistas-e-indices.md) · [Administración local y diagnóstico (pendiente) →](../PLAN-MAESTRO.md)
