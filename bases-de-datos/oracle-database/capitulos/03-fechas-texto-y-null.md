# 03 · Fechas, texto y NULL

[← Capítulo 02](02-consulta-inicial-dual-y-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 04 · Tablas, claves, restricciones y secuencias](04-tablas-claves-restricciones-y-secuencias.md)

## Empieza por la idea

Una sala de lectura necesita una ficha de reserva. Conoce el día y la actividad, pero todavía no sabe la hora de llegada. En Oracle, una fecha es un valor que se puede calcular; el texto es otro tipo y la ausencia de información no significa cero.

## ¿Por qué?

Si una fecha se guarda como texto, una comparación puede depender del formato. Si confundes NULL con cero, un informe puede inventar datos.

## ¿Para qué?

Representar una fecha de forma inequívoca, unir dos textos y distinguir un dato desconocido de uno informado.

## ¿Cómo?

![Una fecha y un texto conocidos; el dato pendiente se reconoce como NULL.](../assets/03-recorrido.svg)

### Las piezas antes de consultar

- `DATE '2027-01-06'` es un literal de fecha de Oracle: la palabra DATE indica el tipo, las comillas simples encierran el literal y los guiones separan año, mes y día en ese orden. No depende del formato de fecha que esté configurado para la sesión. En Oracle DATE también puede almacenar hora, minuto y segundo; este literal empieza a medianoche.
- El signo `+` aplicado a una fecha y un entero añade días; no está uniendo textos.
- `||` son dos barras verticales seguidas: une textos. El espacio que quieras mostrar se incluye dentro de las comillas. `TO_CHAR(fecha, 'YYYY-MM-DD')` convierte la fecha en texto con el formato indicado: YYYY es año de cuatro cifras, MM mes de dos y DD día de dos. La coma separa la fecha del formato y los paréntesis delimitan los argumentos.
- `NULL`, sin comillas, expresa ausencia de valor. `IS NULL` comprueba esa ausencia; `IS NOT NULL` comprueba que hay valor. No uses `= NULL`: la igualdad con un valor desconocido no produce una condición verdadera. Oracle trata actualmente una cadena de longitud cero como NULL, por lo que no es prudente depender de una diferencia entre ambas.
- `CAST(NULL AS VARCHAR2(20))` recupera CAST del capítulo 02: le da a la ausencia un tipo textual de longitud variable, sin convertirla en un dato conocido.
- `NVL(expresion, alternativa)` devuelve el primer argumento si no es NULL o el segundo si lo es. Usaremos dos textos para evitar una conversión de tipos inesperada.
- Recuerda SELECT para obtener valores, FROM DUAL para trabajar con una fila, AS para nombrar columnas, las comas para separarlas y el punto y coma para terminar la instrucción. WHERE conserva las filas que cumplen la condición.

### Paso 1: predice fecha y etiqueta

En el editor SQL de práctica autorizado (Oracle Database Free o FreeSQL para estas consultas), selecciona y ejecuta esta instrucción:

```sql
SELECT TO_CHAR(DATE '2027-01-06' + 2, 'YYYY-MM-DD') AS dia,
       'Sala' || ' norte' AS actividad
FROM DUAL;
```

El resultado esperado es una fila con dia 2027-01-08 y actividad Sala norte. Observa que el espacio está dentro del segundo texto. El cálculo de fecha se hizo antes de convertirla en texto para mostrarla.

### Paso 2: reconoce la ausencia

```sql
SELECT NVL(CAST(NULL AS VARCHAR2(20)), 'Pendiente') AS llegada
FROM DUAL
WHERE NULL IS NULL;
```

Se espera una fila con Pendiente. Eso es una etiqueta de presentación, no una hora inventada. Si cambias WHERE por `WHERE NULL IS NOT NULL`, esperas cero filas. No hay cambios en tablas.

### Paso 3: rectifica una predicción

Si alguien te dice que NULL es igual a 0, pregúntale qué ocurre si llega una reserva con dato desconocido. No uses una fecha inválida como DATE '2027-02-30'; Oracle rechazará el valor. El resultado de la fecha puede mostrarse distinto sin TO_CHAR debido a la configuración regional.

## ¿Cuándo usarlo?

Para informes de reservas, fechas de entregas y registros con información pendiente. Conserva el tipo DATE para calcular y da formato al presentar.

### Practica y comprueba

La actividad "Taller" se realizará tres días después del 28 de enero de 2027. Escribe una consulta de DUAL que muestre la fecha ISO, el texto Taller tarde y una columna aula etiquetada como Por confirmar solo si el aula es NULL. Predice la fecha antes de ejecutar. Sustituye NULL por un texto concreto y comprueba que cambia solo el aula.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** referencias oficiales cotejadas; ejecución en Oracle pendiente. Los resultados son esperados.

[Literales](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Literals.html) · [NULL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Nulls.html) · [TO_CHAR de fecha](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/TO_CHAR-datetime.html) · [NVL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/NVL.html)

[← Capítulo 02](02-consulta-inicial-dual-y-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 04 · Tablas, claves, restricciones y secuencias](04-tablas-claves-restricciones-y-secuencias.md)
