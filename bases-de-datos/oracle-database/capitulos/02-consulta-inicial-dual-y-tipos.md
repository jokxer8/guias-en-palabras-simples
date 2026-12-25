# 02 · Primera consulta: DUAL y tipos

[← Capítulo 01](01-instancia-servicio-esquema-y-conexion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 03 · Fechas, texto y NULL](03-fechas-texto-y-null.md)

## Empieza por la idea

Una sala de cine ficticia necesita comprobar el valor de tres entradas antes de guardar ventas. Con Oracle puedes calcular directamente sin crear tablas propias. Hoy vas a diferenciar números y textos, a acostumbrarte a los tipos de Oracle y a leer los resultados.

## ¿Por qué?

Escribir un dato con el tipo incorrecto puede generar conversiones inesperadas o errores en una consulta.

## ¿Para qué?

Calcular una expresión, asignar encabezados y elegir de forma explícita un tipo numérico y uno de texto.

## ¿Cómo?

![SELECT evalúa expresiones numéricas y de texto sobre la fila única de DUAL.](../assets/02-recorrido.svg)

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

**Resultado esperado:** total numérico de 360 y concepto Entradas. Un cliente puede mostrar 360, 360.0 o 360.00 sin que cambie el valor numérico. No se crean tablas, ni se guardan ventas. Si tecleas el nombre del tipo incorrectamente, Oracle informa un error; revisa que los paréntesis cierren y que CAST reciba la expresión y el tipo. Si se requieren más dígitos de los que permite NUMBER(8,2), revisa el tipo, no escondas el error.

### Paso 2: cambia un solo dato

Prueba con cuatro entradas de 120 y predice 480. Conserva el mismo tipo y texto; así puedes atribuir el cambio al número de entradas y no a otro detalle.

## ¿Cuándo usarlo?

Cuando quieras comprobar fórmulas o tipos antes de usarlos en consultas con tablas o código PL/SQL.

### Practica y comprueba

Una sala de lectura cobra 75 pesos por cada una de cinco visitas. Diseña una consulta con una fila, una columna numérica llamada importe y otra de texto llamada actividad. Predice el resultado antes de ejecutarla; luego cambia cinco a dos y comprueba que solo cambie el valor calculado.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[CAST](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/CAST.html) · [Tipos de datos](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Data-Types.html) · [DUAL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Selecting-from-the-DUAL-Table.html)

[← Capítulo 01](01-instancia-servicio-esquema-y-conexion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 03 · Fechas, texto y NULL](03-fechas-texto-y-null.md)
