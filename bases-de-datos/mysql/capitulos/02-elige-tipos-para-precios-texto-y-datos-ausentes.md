# 02 · Elige tipos para precios, texto y datos ausentes

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Cada dato necesita un tipo que respete su significado

El agua de cortesía cuesta cero. El café del día aún no tiene un precio decidido. El catálogo tiene que poder describir ambos casos sin confundirlos.

## ¿Por qué?

Una cafetería puede no haber fijado todavía el precio de un producto. Guardar un cero lo haría parecer gratuito.

## ¿Para qué?

Representar importes exactos, conservar texto con tildes y distinguir un dato ausente de uno que vale cero.

## ¿Cómo?

![Un nombre se guarda como texto; un precio usa decimales exactos o queda sin valor](../assets/02-recorrido.svg)

En MySQL 8.4, selecciona primero tu base de laboratorio. Necesitas permiso para crear tablas temporales; la tabla vive en esta conexión. Abre una sesión nueva si ya ejecutaste el ejemplo. Configura tu cliente para usar UTF-8.

- `DECIMAL(7,2)` reserva siete cifras en total, dos después del punto.
- `VARCHAR(60)` admite hasta 60 caracteres. `utf8mb4` define cómo almacenarlos; la intercalación define cómo se comparan.
- `DATETIME(3)` guarda una fecha y hora con precisión de milisegundos, sin representar por sí mismo una zona horaria.

**Antes de ejecutar:** `INT` admite enteros para el ID; `PRIMARY KEY` declara que ese ID identifica la fila. `VARCHAR` guarda el nombre, `DECIMAL` el precio exacto y `DATETIME` la hora de recepción. `NOT NULL` exige un dato presente; una columna que permite `NULL` puede registrar un precio desconocido. Antes de ejecutar, señala qué fila debe encontrar `IS NULL` y por qué no debe encontrar el agua.

~~~sql
CREATE TEMPORARY TABLE menu_tipos (
  id INT PRIMARY KEY,
  nombre VARCHAR(60) NOT NULL,
  precio DECIMAL(7,2) NULL,
  recibido DATETIME(3) NOT NULL
) CHARACTER SET utf8mb4;

INSERT INTO menu_tipos VALUES
  (1, 'Té frío', 105.50, '2026-12-17 08:00:00.125'),
  (2, 'Agua de cortesía', 0.00, '2026-12-17 08:00:00.250'),
  (3, 'Café del día', NULL, '2026-12-17 08:00:00.375');

SELECT id, nombre, precio, recibido FROM menu_tipos ORDER BY id;
SELECT id, nombre FROM menu_tipos WHERE precio IS NULL;
~~~

**Resultado esperado:** el primer resultado incluye los IDs 1, 2 y 3; el segundo solo el 3. El agua sí tiene precio: cero.

## ¿Cuándo usarlo?

Cuando diseñes tablas de precios o inventario. Usa `IS NULL` para buscar lo desconocido y `= 0` para lo gratuito.

### Practica y comprueba

Identifica el producto gratuito en una consulta que devuelva solo su nombre.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** Revisión documental; ejecución en MySQL pendiente.

[Tipos exactos](https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html) · [NULL](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html) · [Precisión temporal](https://dev.mysql.com/doc/refman/8.4/en/fractional-seconds.html)

[← 01](01-identifica-tu-servidor-y-tu-base.md) · [03 →](03-consulta-ordena-y-pagina.md)
