# 05 · Separa el esquema, las claves y la numeración

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda nombres de esquema y clave única. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. IDENTITY genera clave, SEQUENCE genera número independiente, UNIQUE limita repetidos y el rollback no garantiza secuencias sin huecos.

**Predice antes de ejecutar:** Dos registros válidos deben compartir comprobante? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Dos números con trabajos distintos

La orden necesita un ID interno. El comprobante tiene una numeración de negocio aparte. Vas a comprobar que ambos aparecen después de registrar dos órdenes, sin dejar objetos en el laboratorio.

## ¿Por qué?

Una orden y un comprobante necesitan identificadores distintos.

## ¿Para qué?

Separar el nombre de la tabla, la identificación de la fila y un número de negocio.

## ¿Cómo?

![Califica el objeto → Distingue los números → Comprueba la unicidad](../assets/05-recorrido.svg)

**Entorno:** SQL Server, con SSMS o sqlcmd y una base de laboratorio descartable. Abre una conexión nueva, sin transacción pendiente, en una base vacía y desechable llamada `Guias_SQLServer_Lab`.

**Antes de ejecutar:** `dbo` es el esquema que agrupa los objetos del ejemplo. `IDENTITY` asigna IDs en la tabla; `SEQUENCE` genera números que se piden con `NEXT VALUE FOR`. `PRIMARY KEY` identifica la orden y `UNIQUE` impide repetir el comprobante. Las comprobaciones iniciales detienen el bloque si el nombre de la base no coincide o si ya existe alguno de los dos objetos de la práctica. Predice qué pares de números saldrán antes de `ROLLBACK`.

```sql
IF DB_NAME() <> N'Guias_SQLServer_Lab'
    THROW 50001, 'Selecciona la base desechable Guias_SQLServer_Lab.', 1;
IF OBJECT_ID(N'dbo.OrdenGuia05') IS NOT NULL
   OR OBJECT_ID(N'dbo.ComprobanteGuia05') IS NOT NULL
    THROW 50002, 'La práctica requiere nombres libres; no borres objetos existentes.', 1;

SET XACT_ABORT ON;
BEGIN TRANSACTION;
CREATE SEQUENCE dbo.ComprobanteGuia05 AS int START WITH 1000 INCREMENT BY 1;
CREATE TABLE dbo.OrdenGuia05 (
  orden_id int IDENTITY(1,1) PRIMARY KEY,
  comprobante int NOT NULL UNIQUE,
  detalle nvarchar(60) NOT NULL
);
INSERT INTO dbo.OrdenGuia05 (comprobante, detalle)
VALUES (NEXT VALUE FOR dbo.ComprobanteGuia05, N'Revisión de pantalla');
INSERT INTO dbo.OrdenGuia05 (comprobante, detalle)
VALUES (NEXT VALUE FOR dbo.ComprobanteGuia05, N'Revisión de teclado');
SELECT orden_id, comprobante, detalle FROM dbo.OrdenGuia05 ORDER BY orden_id;
ROLLBACK TRANSACTION;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Verás 1/1000 y 2/1001. El ensayo revierte sus objetos. Una secuencia que ya existía puede dejar saltos al revertir una transacción que consumió números. Cierra la sesión al terminar.

</details>

## ¿Cuándo usarlo?

Cuando una regla de negocio exige unicidad independientemente de cómo se generó el valor. No prometas numeración sin saltos.

## Ensayo guiado

Antes de ROLLBACK, consulta si hay comprobantes repetidos. No insertes un duplicado en este bloque.

### Investiga y modifica

Compara la identidad interna con el número de comprobante generado, sin insertar duplicados en el bloque original. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Diseño de papel para base desechable Guias_SQLServer_Lab y nombres nuevos; órdenes Recepción y Entrega.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Diseña tabla con identidad y comprobante único; identifica qué columnas no escribe manualmente. |
| Intermedia | Diseña el uso de secuencia 2000, incremento1 y verifica dos filas. |
| Difícil | Declara cómo comprobarías unicidad y rollback en una copia aislada, sin prometer números consecutivos después de fallos. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** En papel, órdenes Recepción y Taller, ID automático y comprobante único: dibuja estructura de tabla.
- **7 días:** Secuencia empieza 3000, incremento 1: muestra dos comprobantes distintos.
- **30 días:** Simula una inserción rechazada tras pedir siguiente valor de secuencia; explica por qué no garantiza correlatividad tras rollback.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; no ejecutado en SQL Server.

[Referencia técnica](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-sequence-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 15–16, 35, 53–58, 70, 78, 88 y 111.

[← Anterior](04-variables-fechas-y-decisiones.md)

**Siguiente, después de practicar:** [Capítulo 06](06-combina-filas-y-resume-por-area.md).
