# 03 · Fechas, texto y NULL

[← Capítulo 02](02-consulta-inicial-dual-y-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Sin consultar el capítulo anterior: Cómo diferencias número y texto? Qué papel tiene DUAL? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** DATE literal exige formato YYYY-MM-DD; + suma días; TO_CHAR formatea; el operador de dos barras verticales conecta textos; NVL devuelve el primer texto si no es nulo, o la alternativa; NULL indica ausencia.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una sala de lectura necesita una ficha de reserva. Conoce el día y la actividad, pero todavía no sabe la hora de llegada. En Oracle, una fecha es un valor que se puede calcular; el texto es otro tipo y la ausencia de información no significa cero.

## ¿Por qué?

Si una fecha se guarda como texto, una comparación puede depender del formato. Si confundes NULL con cero, un informe puede inventar datos.

## ¿Para qué?

Representar una fecha de forma inequívoca, unir dos textos y distinguir un dato desconocido de uno informado.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Una fecha y un texto conocidos; el dato pendiente se reconoce como NULL.](../assets/03-recorrido.svg)

</details>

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

<details>
<summary>Comprueba después de predecir</summary>

El resultado esperado es una fila con dia 2027-01-08 y actividad Sala norte. Observa que el espacio está dentro del segundo texto. El cálculo de fecha se hizo antes de convertirla en texto para mostrarla.

</details>

### Paso 2: reconoce la ausencia

```sql
SELECT NVL(CAST(NULL AS VARCHAR2(20)), 'Pendiente') AS llegada
FROM DUAL
WHERE NULL IS NULL;
```

<details>
<summary>Abre después de registrar tu predicción</summary>

Se espera una fila con Pendiente. Eso es una etiqueta de presentación, no una hora inventada. Si cambias WHERE por `WHERE NULL IS NOT NULL`, esperas cero filas. No hay cambios en tablas.

</details>

### Paso 3: rectifica una predicción

Si alguien te dice que NULL es igual a 0, pregúntale qué ocurre si llega una reserva con dato desconocido. No uses una fecha inválida como DATE '2027-02-30'; Oracle rechazará el valor. El resultado de la fecha puede mostrarse distinto sin TO_CHAR debido a la configuración regional.

## ¿Cuándo usarlo?

Para informes de reservas, fechas de entregas y registros con información pendiente. Conserva el tipo DATE para calcular y da formato al presentar.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Suma 2 días al 2027-01-30, muestra ISO. | La fecha calculada se presenta en formato ISO y respeta cambio de mes. |
| Intermedio | Suma 3 días al 2027-02-27 y muestra texto de aula B2 no nula. | Muestra fecha que atraviesa fin de febrero y aula no nula sin alterar datos. |
| Difícil | Muestra actividad con fecha 2027-12-31+1, actividad Danza y etiqueta compuesta “Actividad: Danza”; aula NULL; sustituye aula y compara únicamente ese campo. | Compara ambas consultas conservando fecha y actividad, y modifica solo presentación de aula. |

[Pistas progresivas](../practicas/03-pistas.md) · [Rectifica tus resultados](../practicas/03-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. DATE literal exige formato YYYY-MM-DD. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

La actividad "Taller" se realizará tres días después del 28 de enero de 2027. Escribe una consulta de DUAL que muestre la fecha ISO, el texto Taller tarde y una columna aula etiquetada como Por confirmar solo si el aula es NULL. Predice la fecha antes de ejecutar. Sustituye NULL por un texto concreto y comprueba que cambia solo el aula.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** referencias oficiales cotejadas; ejecución en Oracle pendiente. Los resultados son esperados.

[Literales](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Literals.html) · [NULL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Nulls.html) · [TO_CHAR de fecha](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/TO_CHAR-datetime.html) · [NVL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/NVL.html)

[← Capítulo 02](02-consulta-inicial-dual-y-tipos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Fecha DATE '2027-02-27' más 2 días, formato ISO.
- **7 días:** Actividad Cine y aula 'B2', fecha 2027-12-30+2, etiqueta compuesta.
- **30 días:** Aula NULL en misma ficha: muestra sin aula con NVL, conserva fecha/actividad y distingue presentación de modificación.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 04](04-tablas-claves-restricciones-y-secuencias.md).
