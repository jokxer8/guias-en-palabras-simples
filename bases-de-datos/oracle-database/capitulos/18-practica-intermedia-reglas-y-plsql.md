# 18 · Práctica intermedia: reglas y PL/SQL

[← Capítulo 17](17-practica-facil-catalogo-y-consultas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [19 · Práctica avanzada: recuperación y permisos →](19-practica-avanzada-recuperacion-y-permisos.md)

## Antes de empezar: recupera y anticipa

Una tienda calcula un cargo por preparación y no debe registrar un importe si la cantidad es inválida. Recupera [bloques](08-bloques-plsql-y-variables.md), [decisiones](09-decisiones-bucles-y-colecciones.md), [funciones](10-procedimientos-y-funciones.md) y [excepciones](12-excepciones-registros-de-error-y-paquetes.md). Trabaja con bloques locales y datos ficticios; explica reglas, caso negativo y resultado.

## Las piezas antes de escribir código

- DECLARE define variables y funciones locales; BEGIN/END delimitan instrucciones. IF ... THEN ... END IF decide. RETURN termina la función y devuelve un dato. := asigna, IS NULL comprueba ausencia y OR combina alternativas. La coma separa argumentos.
- Una salida negativa de este ejemplo es un código de rechazo convenido, no un importe válido. No guardes ni cobres una salida negativa. DBMS_OUTPUT.PUT_LINE imprime. En SQL*Plus habilita SET SERVEROUTPUT ON; / ejecuta el bloque.
- SELECT ... INTO exige una fila exactamente. NO_DATA_FOUND significa ninguna y TOO_MANY_ROWS varias. Un cero válido debe conservarse. No uses WHEN OTHERS para ocultar un fallo; propágalo con RAISE.

## Observa, predice y comprueba

Cargo ficticio: 10 por unidad; si hay entre 0 y 2 unidades, suma cargo fijo 6, a partir de 3 no lo suma. Negativo o ausente devuelve -1 como código de rechazo. Predice cantidad 0,2,3,4,-1,NULL antes de leer resultado.

```sql
SET SERVEROUTPUT ON
DECLARE
  FUNCTION cargo(n IN NUMBER) RETURN NUMBER IS
  BEGIN
    IF n IS NULL OR n < 0 THEN RETURN -1; END IF;
    IF n < 3 THEN RETURN n * 10 + 6; END IF;
    RETURN n * 10;
  END cargo;
BEGIN
  DBMS_OUTPUT.PUT_LINE(cargo(0));
  DBMS_OUTPUT.PUT_LINE(cargo(2));
  DBMS_OUTPUT.PUT_LINE(cargo(3));
  DBMS_OUTPUT.PUT_LINE(cargo(4));
  DBMS_OUTPUT.PUT_LINE(cargo(-1));
  DBMS_OUTPUT.PUT_LINE(cargo(NULL));
END;
/
```

<details><summary>Resultado esperado y explicación</summary>

6,26,30,40,-1,-1. Si cambias n<3 a n<=3 obtienes 36 para 3, un error de frontera. Si omites IS NULL, devuelve NULL, no -1. Solo acepta cantidades enteras en este caso: los datos de prueba son enteros o NULL.

</details>

<details><summary>Mapa visual después de tu predicción</summary>

![Valida entrada → Clasifica regla → Contrasta salida](../assets/18-recorrido.svg)

</details>

## Tres retos independientes

Registra predicción, razonamiento, resultado y criterios de aceptación antes de abrir las pistas o la rectificación. Utiliza datos ficticios únicamente; una traza conceptual no equivale a ejecutar el motor.

### Fácil

Escribe función local cuota(n IN NUMBER) RETURN NUMBER: cada paquete cuesta 12, cargo fijo 8 solo si 0<=n<4; devuelve -1 si n<0 o NULL. Datos enteros -2,0,3,4,5,NULL. Entrega bloque con función, llamadas, tabla predicha y prueba de frontera.

### Intermedia

Saldos ID/valor: 1/0,2/12,2/13. Escribe bloque local como 12, con SELECT INTO y mensaje distinto para saldo válido, no encontrado y ambiguo. Usa objetivo 1,3,2 en ejecuciones independientes. Para que ninguna restricción de una tabla impida preparar el dato deliberadamente duplicado, usa esta fuente auxiliar dentro del FROM de tu SELECT INTO (no es la solución del bloque):

```sql
(
    SELECT 1 id, 0 valor FROM dual
    UNION ALL SELECT 2, 12 FROM dual
    UNION ALL SELECT 2, 13 FROM dual
)
```

DUAL permite crear cada fila de ejercicio; UNION ALL conserva las tres filas, incluso los dos IDs 2 (como en capítulo 05). El alias valor nombra la segunda columna. Filtra por la variable objetivo declarada en el bloque. Entrega los tres resultados previstos; no elijas fila arbitraria.

### Difícil

Simula lote de registros 10/5,11/0,12/-3,13/7, donde el ID 11 ya existe con valor 2. Política: lote completo solo si IDs únicos y valores no negativos; no modificar estado previo si algún registro falla. Traza validación y decisión de transacción; distingue duplicado y valor negativo. No ejecutas DML real. Aceptación: no registrar parcial como éxito.

[Pistas progresivas](../practicas/18-pistas.md) · [Rectifica tu solución](../practicas/18-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. No es una nota acumulativa ni acredita dominio de producción.

- **24 h:** cuota 3,4 y NULL según reto fácil.
- **7 días:** ID 5/0,6/6,6/7: objetivos 5,6,7.
- **30 días:** existente ID 8/2, lote 9/0 y 8/1: decisión según reto difícil.

Consulta las claves de recuperación después del intervalo. Repite los retos sin ayuda antes de decidir si avanzas.

**Validación documental:** referencias revisadas; motor pendiente. [Contraprueba de diseño](../practicas/18-rectifica-tu-solucion.md#contraprueba-de-diseño).

[PL/SQL: subprogramas](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/plsql-subprograms.html) · [Excepciones](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/pl-sql-error-handling.html) · [ROLLBACK](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/ROLLBACK.html)

[← Capítulo 17](17-practica-facil-catalogo-y-consultas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [19 · Práctica avanzada: recuperación y permisos →](19-practica-avanzada-recuperacion-y-permisos.md)
