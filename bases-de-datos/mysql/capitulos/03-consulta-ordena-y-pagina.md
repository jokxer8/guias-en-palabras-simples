# 03 · Consulta, ordena y pagina un catálogo

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Abrir una página sin perder el orden

Imagina una búsqueda en un menú: escribes «te», aparecen tres tés y la pantalla solo tiene espacio para dos. Primero filtraremos; después ordenaremos por precio e ID; por último cortaremos la página.

## ¿Por qué?

Al mostrar dos productos por página, un orden incompleto puede cambiar de sitio los que empatan. También conviene decidir si buscar «te» debe encontrar «Té».

## ¿Para qué?

Elegir columnas, comparar texto según una regla explícita y obtener páginas con un orden estable para un conjunto de datos fijo.

## ¿Cómo?

![Filtra por nombre, ordena por precio e ID y escoge una página](../assets/03-recorrido.svg)

Los acentos graves de `\`order\`` delimitan un identificador reservado; las comillas simples de `'te%'` delimitan texto. En un diseño nuevo resulta más claro llamar a la columna `nombre`. El comentario de línea empieza con dos guiones seguidos de un espacio. En `utf8mb4_0900_ai_ci`, `ai` ignora acentos y `ci` ignora mayúsculas al comparar; los valores almacenados conservan su escritura. Ordena por ID como desempate.

**Antes de ejecutar:** `LIKE 'te%'` pide un nombre que empiece por ese texto (`%` admite lo que siga). `LIMIT 2` devuelve hasta dos filas; `OFFSET` salta filas una vez ordenadas. Antes de mirar el resultado, compara los precios de los tés y usa el ID para decidir cuál va primero si hay empate.

Ejecuta en una base de práctica con MySQL 8.4 y cliente UTF-8. La tabla temporal solo vive en esta conexión.

~~~sql
CREATE TEMPORARY TABLE menu_paginas (
  id INT PRIMARY KEY,
  `order` VARCHAR(60) NOT NULL,
  precio DECIMAL(7,2) NOT NULL
) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;

INSERT INTO menu_paginas VALUES
  (1, 'Té negro', 105.00), (2, 'Té verde', 105.00),
  (3, 'Te frío', 120.00), (4, 'Café', 90.00);

-- Primera página: los dos primeros tés.
SELECT id, `order` AS bebida, precio
FROM menu_paginas
WHERE `order` LIKE 'te%'
ORDER BY precio, id
LIMIT 2 OFFSET 0;

-- Segunda página: omite dos filas del mismo resultado ordenado.
SELECT id, `order` AS bebida, precio
FROM menu_paginas
WHERE `order` LIKE 'te%'
ORDER BY precio, id
LIMIT 2 OFFSET 2;
~~~

**Resultado esperado:** primera página: IDs 1 y 2; segunda página: ID 3. «Café» no coincide.

## ¿Cuándo usarlo?

Al construir catálogos pequeños. Si los datos cambian entre consultas, el desempate no evita desplazamientos entre páginas: la demostración asume datos fijos.

### Practica y comprueba

Obtén solo el segundo té, con páginas de una fila. Conserva filtro y orden.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** Revisión documental; ejecución en MySQL pendiente.

[SELECT y LIMIT](https://dev.mysql.com/doc/refman/8.4/en/select.html) · [Identificadores](https://dev.mysql.com/doc/refman/8.4/en/identifiers.html) · [Intercalaciones](https://dev.mysql.com/doc/refman/8.4/en/charset-collation-names.html)

[← 02](02-elige-tipos-para-precios-texto-y-datos-ausentes.md) · [04 · Diseña una tabla y comprueba cómo cambia →](04-disena-y-modifica-una-tabla.md)
