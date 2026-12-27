# 02 · Elige tipos para precios, texto y datos ausentes

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda que la sesión y la base seleccionada no son el mismo objeto. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. DECIMAL(7,2) admite siete dígitos totales y dos decimales; DATETIME(3) conserva milisegundos, VARCHAR admite texto variable y NULL significa ausencia.

**Predice antes de ejecutar:** Qué distingue el agua de cortesía del café sin precio? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

**Antes de ejecutar:** `INT` admite enteros para el ID y `PRIMARY KEY` declara que ese ID identifica la fila. `NOT NULL` exige un dato presente; una columna que permite `NULL` puede registrar un precio desconocido. Señala qué fila debe encontrar `IS NULL` y por qué no debe encontrar el agua.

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

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** el primer resultado incluye los IDs 1, 2 y 3; el segundo solo el 3. El agua sí tiene precio: cero.

</details>

## ¿Cuándo usarlo?

Cuando diseñes tablas de precios o inventario. Usa `IS NULL` para buscar lo desconocido y `= 0` para lo gratuito.

## Ensayo guiado

Identifica el producto gratuito en una consulta que devuelva solo su nombre.

### Investiga y modifica

Cambia solo un nombre con tilde y comprueba que se conserva. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa menú del ejemplo y añade 4/Té limón/0.00/2026-12-17 08:01:00.125 y 5/Jugo/NULL/2026-12-17 08:02:00.250.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista los precios ausentes sin confundirlos con cero. |
| Intermedia | Lista precios confirmados y conserva nombre y milisegundos. |
| Difícil | Explica qué tipo elegir para dinero y por qué un precio ausente no puede contarse como gratuito; verifica ambos grupos. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Artículos 1/Té/0.00/08:00:00.125,2/Café/NULL/08:01:00.250 y 3/Agua/1.25/08:02:00.125: distingue ausente.
- **7 días:** Lista precios presentes con nombre y marca de milisegundos, sin alterar DECIMAL(7,2).
- **30 días:** Una tienda totaliza gratuitos: separa precio cero, precio sin registrar y positivo. Justifica escala de dinero y coteja tres registros.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; ejecución en MySQL pendiente.

[Tipos exactos](https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html) · [NULL](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html) · [Precisión temporal](https://dev.mysql.com/doc/refman/8.4/en/fractional-seconds.html)

[← 01](01-identifica-tu-servidor-y-tu-base.md)

**Siguiente, después de practicar:** [Capítulo 03](03-consulta-ordena-y-pagina.md).
