# 12 · Excepciones, registros de error y paquetes

[← Capítulo 11](11-cursores-y-procesamiento-por-lotes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Objetos, jerarquías y disparadores

## Antes de empezar: recupera y anticipa

Una tienda pide el importe de una tarjeta de regalo: cero es dato válido, ausencia es un problema distinto y dos coincidencias contradicen la regla de unicidad. Aprenderás a tratar cada situación y a diseñar rutinas agrupadas. Recupera [bloques y salida](08-bloques-plsql-y-variables.md), [rutinas](10-procedimientos-y-funciones.md) y [cursores](11-cursores-y-procesamiento-por-lotes.md). Los ejemplos consultan datos ficticios desde DUAL; usa el motor solo en laboratorio desechable o resuelve en papel.

## Las piezas antes de escribir código

- Una excepción interrumpe la ejecución normal del bloque y transfiere al tratamiento `EXCEPTION`. `WHEN NO_DATA_FOUND THEN` se activa si SELECT INTO no devuelve filas; `WHEN TOO_MANY_ROWS THEN` si devuelve más de una. No uses una consulta agregada COUNT para provocar NO_DATA_FOUND: genera una fila incluso si no hay coincidencias.
- `SELECT importe INTO saldo FROM ...` coloca exactamente una fila en variable. El nombre saldo conserva un valor numérico; 0 es válido. `DBMS_OUTPUT.PUT_LINE` muestra texto o valor; no guarda un registro persistente.
- `SQLCODE` y `SQLERRM` permiten consultar código y mensaje dentro del tratamiento de error. En un sistema real registra contexto mínimo, código y motivo sin datos sensibles, y define política de transacción. `WHEN OTHERS THEN` captura otros errores; si no sabes resolverlos, vuelve a propagarlos con `RAISE;`; no uses la captura universal para devolver éxito. El error no acredita rollback completo.
- Un paquete agrupa subprogramas relacionados. La especificación publica el contrato, el cuerpo implementa; un consumidor usa `paquete.funcion(...)`. En esta lección escribe un diseño, no CREATE PACKAGE: necesitaría privilegios, DDL y ciclo de despliegue. Un contrato puede especificar entrada NUMBER y salida NUMBER, sin revelar implementación; distingue funciones de acciones, según el capítulo 10.

## Observa, predice y comprueba

Datos de tarjetas ficticias: ID 1/0, 2/15, 2/20. Ejecuta una vez el bloque con objetivo 1; antes predice qué ocurrirá con objetivo 3 y 2.
```sql
DECLARE
    saldo NUMBER;
    objetivo NUMBER := 1;
BEGIN
    SELECT importe INTO saldo FROM (
        SELECT 1 AS id, 0 AS importe FROM dual
        UNION ALL SELECT 2, 15 FROM dual
        UNION ALL SELECT 2, 20 FROM dual
    ) WHERE id = objetivo;
    DBMS_OUTPUT.PUT_LINE(saldo);
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE('Sin coincidencia');
    WHEN TOO_MANY_ROWS THEN
        DBMS_OUTPUT.PUT_LINE('Coincidencia ambigua');
    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE(SQLCODE);
        RAISE;
END;
/
```
<details><summary>Contrasta los tres casos</summary>

1 imprime 0; 3 sin coincidencia; 2 coincidencia ambigua. Los casos de dos filas no deben elegir una al azar. Otro error se propaga; la salida de código no equivale a un registro persistente.

</details>

En el papel, diseña paquete Tarjetas con función saldo(id NUMBER) RETURN NUMBER y procedimiento mostrar(importe NUMBER). Anota que la consulta y la regla de exactamente una fila pertenecen al cuerpo, mientras la firma pertenece al contrato. El cliente solo conoce qué enviar y qué recibe.

Cambia una condición de filtrado: prueba 1,2,3 antes y después. Si todas las excepciones se muestran como «Sin coincidencia», revisa las ramas; no se pueden diagnosticar duplicados desde ese mensaje. Un registro de error persistente se diseñaría aparte, con fecha y contexto mínimo, acceso restringido y comportamiento ante reversión explícito. No guardes mensajes completos que puedan contener información delicada.

<details><summary>Mapa visual después de tu predicción</summary>

![Una fila → Separa errores → Contrato y cuerpo](../assets/12-recorrido.svg)

</details>

## Tres retos independientes

Usa únicamente los datos de cada caso. Registra primero tu predicción y su motivo. Entrega tus instrucciones o traza, resultado observado si hay entorno y justificación. No reutilices datos de otro reto.

### Fácil

Pedidos ficticios: 10/0, 11/30, 11/40. Adapta SELECT INTO y tratamientos para solicitudes 10,11,12. Aceptación: diferencia 0, ausencia y ambigüedad.

### Intermedia

Una aplicación consulta 20/5, 21/0, 22/7,22/8. Diseña cuatro pruebas para IDs 20,21,22,23. Entrega clasificación y un esquema de registro mínimo para ambigüedad sin valores privados. Aceptación: saldo normal 5 y legítimo 0, diagnóstico separado en dos errores.

### Difícil

Diseña paquete de Salas: función cupos(id NUMBER) RETURN NUMBER y procedimiento mostrar(cupos NUMBER). Datos ficticios 31/0,32/5,32/9; ID 33 ausente. Describe especificación, cuerpo, casos y cómo evita convertir una excepción desconocida en «Sin coincidencia». Aceptación: distingue contratos y tres estados, y no promete guardar registro con DBMS_OUTPUT.

[Pistas progresivas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 aún no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Esta escala no es una nota sobre 100; si no tienes motor, registra ejecución pendiente.

- **24 h:** ID 1/0 y 2 ausente: predice valor y excepción.
- **7 días:** ID 6 con dos valores 4 y 7; ID 7 con 0; ID 8 no existe. Clasifica.
- **30 días:** Un contrato devuelve cero para cualquier error: plantea casos que detectan confusión y qué registrar sin revelar saldo.

Consulta las claves de recuperación en la rectificación solo después de tu intento.

**Pausa de módulo 3 (09–12):** [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-3). Intenta sin ayuda, conserva tus pruebas, aplica la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y refuerza desde el [capítulo 09](09-decisiones-bucles-y-colecciones.md). Los intervalos acumulativos empiezan después de cerrar el módulo; no sustituyen los repasos individuales.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/12-rectifica-tu-solucion.md#contraprueba-de-diseño) describe el alcance. El aprendizaje con estudiantes aún no se ha medido.

[Exception handling](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/plsql-error-handling.html) · [PL/SQL Packages](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/plsql-packages.html)

[← Capítulo 11](11-cursores-y-procesamiento-por-lotes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Objetos, jerarquías y disparadores
