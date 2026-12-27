# 02 · Primera consulta: DUAL y tipos

[← Capítulo 01](01-instancia-servicio-esquema-y-conexion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Sin consultar el capítulo anterior: Qué devuelve DUAL? Qué diferencia hay entre etiqueta y valor? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** * multiplica aquí, CAST convierte a tipo solicitado, VARCHAR2 representa texto, NUMBER número; alias AS cambia encabezado no valor.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una sala de cine ficticia necesita comprobar el valor de tres entradas antes de guardar ventas. Con Oracle puedes calcular directamente sin crear tablas propias. Hoy vas a diferenciar números y textos, a acostumbrarte a los tipos de Oracle y a leer los resultados.

## ¿Por qué?

Escribir un dato con el tipo incorrecto puede generar conversiones inesperadas o errores en una consulta.

## ¿Para qué?

Calcular una expresión, asignar encabezados y elegir de forma explícita un tipo numérico y uno de texto.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![SELECT evalúa expresiones numéricas y de texto sobre la fila única de DUAL.](../assets/02-recorrido.svg)

</details>

### Las piezas antes de la primera consulta

- Una **expresión** es algo que Oracle puede evaluar para obtener un valor. Un número no lleva comillas si quieres usarlo como número; un texto literal se encierra entre comillas simples.
- `NUMBER` es un tipo numérico de Oracle. `NUMBER(8,2)` permite hasta ocho dígitos de precisión total, dos a la derecha del separador decimal. La coma separa precisión y escala. Para este ejemplo hay margen suficiente.
- `VARCHAR2` almacena texto de longitud variable. `VARCHAR2(20)` indica un máximo de 20 unidades según la configuración de longitud aplicable; para caracteres básicos de este ejemplo es suficiente. Los paréntesis describen las características del tipo.
- `CAST(valor AS tipo)` pide convertir el valor al tipo indicado. Ese `AS` interno introduce el tipo de destino; el `AS` exterior nombra la columna, tal como en el capítulo anterior.
- El signo `*` multiplica. Los espacios hacen legible la instrucción, no cambian el cálculo. Comas separan columnas; el punto y coma termina la instrucción. Usamos `FROM DUAL` por compatibilidad incluso si una versión reciente permite omitirlo.

### Paso 1: calcula antes de escribir

Predice cuánto cuestan 3 entradas de 120. En el mismo editor SQL del capítulo anterior, ejecuta una sola consulta:

```sql
SELECT CAST(3 * 120 AS NUMBER(8,2)) AS total,
       CAST('Entradas' AS VARCHAR2(20)) AS concepto
FROM DUAL;
```

Primero se multiplica 3 por 120. Después se convierte el resultado a un tipo numérico con dos decimales reservados. El texto Entradas se convierte a VARCHAR2. Finalmente se devuelven dos columnas de una sola fila.

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** total numérico de 360 y concepto Entradas. Un cliente puede mostrar 360, 360.0 o 360.00 sin que cambie el valor numérico. No se crean tablas, ni se guardan ventas. Si tecleas el nombre del tipo incorrectamente, Oracle informa un error; revisa que los paréntesis cierren y que CAST reciba la expresión y el tipo. Si se requieren más dígitos de los que permite NUMBER(8,2), revisa el tipo, no escondas el error.

</details>

### Paso 2: cambia un solo dato

<details>
<summary>Abre después de registrar tu predicción</summary>

Prueba con cuatro entradas de 120 y predice 480. Conserva el mismo tipo y texto; así puedes atribuir el cambio al número de entradas y no a otro detalle.

</details>

## ¿Cuándo usarlo?

Cuando quieras comprobar fórmulas o tipos antes de usarlos en consultas con tablas o código PL/SQL.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Calcula 4×30 con alias total en SELECT DUAL. | La consulta devuelve una fila, importe numérico y encabezado solicitado. |
| Intermedio | Consulta 2 visitas a 75 y etiqueta Visitas; cambia a 3 visitas sin modificar texto. | La etiqueta permanece idéntica al modificar cantidad y se compara el resultado numérico. |
| Difícil | Muestra subtotal 5×20 y actividad Lectura en una fila; conserva tipos numérico/textual, cambia factor a 0 y explica por qué no se guardó fila. | Conserva una fila y los tipos, incluso cuando el cálculo da cero; explica ausencia de escritura. |

[Pistas progresivas](../practicas/02-pistas.md) · [Rectifica tus resultados](../practicas/02-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. * multiplica aquí, CAST convierte a tipo solicitado, VARCHAR2 representa texto, NUMBER número. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Una sala de lectura cobra 75 pesos por cada una de cinco visitas. Diseña una consulta con una fila, una columna numérica llamada importe y otra de texto llamada actividad. Predice el resultado antes de ejecutarla; luego cambia cinco a dos y comprueba que solo cambie el valor calculado.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[CAST](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/CAST.html) · [Tipos de datos](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Data-Types.html) · [DUAL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Selecting-from-the-DUAL-Table.html)

[← Capítulo 01](01-instancia-servicio-esquema-y-conexion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Calcula 3 entradas a 40 desde DUAL, encabezado total.
- **7 días:** Etiqueta Museo y cambia cantidad de 2 a 5 a 30; conserva texto.
- **30 días:** Cantidad cero a 45: distingue 0 numérico de texto y explica por qué no se guardó fila.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 03](03-fechas-texto-y-null.md).
