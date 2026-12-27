# 03 · Consulta, ordena y pagina un catálogo

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda tipo de dato, comillas y alias. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. LIKE compara un patrón, % representa cualquier continuación; los acentos dependen de la colación; OFFSET omite filas y LIMIT limita.

**Predice antes de ejecutar:** Cuál té corresponde al primer ID entre dos precios iguales? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** primera página: IDs 1 y 2; segunda página: ID 3. «Café» no coincide.

</details>

## ¿Cuándo usarlo?

Al construir catálogos pequeños. Si los datos cambian entre consultas, el desempate no evita desplazamientos entre páginas: la demostración asume datos fijos.

## Ensayo guiado

Obtén solo el segundo té, con páginas de una fila. Conserva filtro y orden.

### Investiga y modifica

Conserva el orden y mueve solo OFFSET una fila para ver el solapamiento. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Menú del ejemplo más (5,Té blanco,105.00).

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Devuelve los dos tés más baratos ordenados con desempate. |
| Intermedia | Entrega las páginas consecutivas de tamaño dos y demuestra que no repiten IDs. |
| Difícil | Compara patrón de texto de tés y precio máximo 105.00 sin paginar; explica por qué limitar y hacer OFFSET sin orden estable no es reproducible. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Menú 4/Té rojo/18,1/Té verde/18,6/Té negro/20,5/Café/15: dos tés más baratos.
- **7 días:** Separa páginas de tamaño dos con mismo orden precio e ID.
- **30 días:** Añade Té azul ID2 a 18 y repite; predice dónde cambiará el índice de página, sin confiar en orden implícito.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; ejecución en MySQL pendiente.

[SELECT y LIMIT](https://dev.mysql.com/doc/refman/8.4/en/select.html) · [Identificadores](https://dev.mysql.com/doc/refman/8.4/en/identifiers.html) · [Intercalaciones](https://dev.mysql.com/doc/refman/8.4/en/charset-collation-names.html)

[← 02](02-elige-tipos-para-precios-texto-y-datos-ausentes.md) · [04

**Siguiente, después de practicar:** [Capítulo 04](04-disena-y-modifica-una-tabla.md).
