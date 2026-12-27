# 02 · Trabaja con tipos, conversiones y texto Unicode

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-distingue-instancia-y-base.md)

## Recupera y prepara

Recuerda motor y base seleccionada. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. N delante de comillas indica Unicode; CAST fuerza un tipo; TRY_CONVERT retorna NULL si una conversión admitida falla.

**Predice antes de ejecutar:** Qué diferencia hay entre el literal con ñ y una cifra que no se puede convertir? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Un nombre con ñ y un precio que tal vez no se puede convertir

El taller recibe «Piñón» como nombre y dos textos donde espera importes. Aprenderás a conservar el nombre y a identificar qué texto puede convertirse en un número.

## ¿Por qué?

Si el taller guarda los importes como texto, no siempre podrá sumarlos. Y un nombre como «Piñón» no debería depender de que la página de códigos reconozca el acento.

## ¿Para qué?

Elige un tipo según lo que representa el dato. Usa `decimal(8,2)` para un importe con dos decimales (ocho dígitos en total, seis antes del punto) y `nvarchar` para almacenar nombres en Unicode. En T-SQL, escribe el prefijo `N` en los literales Unicode, como `N'Piñón'`.

## ¿Cómo?

![Nombre o importe → tipo y conversión → valor o NULL](../assets/02-recorrido.svg)

**Antes de ejecutar:** `CAST` convierte una expresión a un tipo indicado y `AS` también se usa fuera de `CAST` para poner una etiqueta a la salida. `TRY_CONVERT` devuelve `NULL` si una conversión admitida no se logra. Clasifica `N'24.50'` y `N'por revisar'`: ambos son texto al entrar, pero solo uno representa un importe.

Ejecuta en una conexión de laboratorio de SQL Server. La consulta no crea ni cambia tablas.

```sql
SELECT N'Piñón' AS pieza,
       CAST(24.50 AS decimal(8,2)) AS precio,
       TRY_CONVERT(decimal(8,2), N'24.50') AS importe_valido,
       TRY_CONVERT(decimal(8,2), N'por revisar') AS importe_invalido;
```

**Comprueba:** la pieza conserva su nombre, las dos primeras expresiones de importe valen 24.50 y la última devuelve `NULL`. Con `CAST` o `CONVERT`, un texto de este ejemplo que no representa un decimal daría error. `TRY_CONVERT` devuelve `NULL` cuando falla una conversión admitida; una conversión explícitamente prohibida puede dar error de todos modos.

## ¿Cuándo usarlo?

Al diseñar una columna o importar filas. Conserva el texto original si necesitas distinguir entre un valor ausente y uno inválido: ambos pueden acabar como `NULL` después de la conversión.

## Ensayo guiado

Convierte dos textos de una lista de precios: `N'19.90'` y `N'pendiente'`. Conserva lo recibido al lado del importe convertido.

### Investiga y modifica

Cambia solo el texto de la cifra válida y repite. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Tres piezas: Tornillo/12.50, Piñón/0.00, Arandela/'por revisar'.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Presenta Piñón con texto Unicode y decimal exacto. |
| Intermedia | Convierte los tres precios textuales y marca el inválido. |
| Difícil | Explica por qué cero y NULL de conversión no equivalen; presenta prueba de cada caso sin reemplazar el inválido por cero. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Piezas Piñón N'0.00', Eje N'15.20', Unión N'pendiente': convierte precios.
- **7 días:** Conserva texto original y resultado decimal, marca inválido.
- **30 días:** Un reporte muestra pendiente como 0: separa inválido de cero con casos anteriores y explica por qué alterar la fuente no resuelve.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental; ejecución pendiente en SQL Server.

[Tipos decimal y numeric](https://learn.microsoft.com/en-us/sql/t-sql/data-types/decimal-and-numeric-transact-sql) · [nchar y nvarchar](https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql) · [TRY_CONVERT](https://learn.microsoft.com/en-us/sql/t-sql/functions/try-convert-transact-sql)

**Siguiente, después de practicar:** [Capítulo 03](03-consultas-alias-orden-y-paginacion.md).
