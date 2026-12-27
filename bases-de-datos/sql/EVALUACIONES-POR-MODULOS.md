# Evaluaciones acumulativas · sql

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## 01–04 · Reporte de becas para un centro cultural

**Escenario y datos:** Crea o prepara en una sesión desechable la tabla becas(id INTEGER, area TEXT, horas INTEGER). Datos: 1/arte/0, 2/música/3, 3/arte/NULL, 4/música/3, 5/arte/2.

**Reto y entregables:** Entrega (1) listado de área y horas ordenado por horas e ID, explicando ausencia; (2) IDs de música con hasta 3 horas; (3) resumen por área con filas, mediciones numéricas y suma. Predice y comprueba el empate, el cero y NULL.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 05–09 · Revisión de inscritos de un club

**Escenario y datos:** Dos listas de códigos: mañana A1,A1,B2; tarde B2,C3. Además tabla socios(id,nombre): 1/Luz,2/Tomás,3/Eva; pagos(id,socio_id,estado): 1/1/confirmado,2/1/pendiente,3/2/pendiente. Prepara tablas temporales según los ejemplos.

**Reto y entregables:** Entrega (1) códigos presentes en ambas listas y exclusivos de cada turno; (2) informe de pagos confirmados por socio, incluyendo ceros, más socios sin ningún pago; (3) modifica en transacción el estado de pago 3, compara filas y revierte. Registra que el resultado inicial sigue intacto.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 10–15 · Informe de donaciones repetidas

**Escenario y datos:** Tabla donaciones(fila INTEGER,codigo TEXT,estado TEXT): 1/X/abierto,2/X/cerrado,3/Y/abierto,4/Z/cerrado,5/Y/abierto. En SQLite en memoria.

**Reto y entregables:** Entrega (1) ranking y una consulta que conserva la última fila por código sin borrarlas; (2) una vista con fila y estado y consulta parametrizada para dos estados; (3) compara planes de lectura antes/después de índice y redacta una conclusión sobre datos y acceso. No prometas mejora de rendimiento sin medición.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## Rúbrica y seguimiento

Valora de 0 a 2 cada criterio: consulta/diseño correcto, comprensión y justificación, comprobación del caso límite, seguridad y autonomía (0: no demostrado; 1: parcialmente; 2: demostrado). Máximo 10. Ante una acción insegura o datos reales, detén la práctica aunque el resultado sea correcto. Repite los criterios incompletos pasadas 24 h; una semana después cambia el conjunto y en un mes resuelve un escenario distinto. Esta rúbrica orienta el aprendizaje; no acredita competencia profesional. Consulta las [rúbricas](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
