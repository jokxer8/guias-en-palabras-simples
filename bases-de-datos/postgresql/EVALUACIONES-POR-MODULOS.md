# Evaluaciones acumulativas · postgresql

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## 01–04 · Registro de turnos

**Escenario y datos:** Sesión psql autorizada. Datos ficticios: 1/“  Elisa  ”/tarifa 1.20/true, 2/“ ”/2.00/false, 3/NULL/1.50/NULL. Instante 2026-12-27 23:45:00−04:00, duración 30 min.

**Reto y entregables:** Entrega (1) base y rol identificados; (2) ajuste de tarifa +0.10 exacto y clasificación true/false/NULL; (3) nombre recortado y representación UTC/local del instante y retorno. Demuestra que texto vacío y valor ausente no son iguales en origen.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 05–09 · Seguimiento de entrega de paquetes

**Escenario y datos:** Entregas con identidad: Mapa/estante D, Regla/estante E. Eventos JSONB 1 zona este tipo sensor, 2 zona este sin tipo, 3 zona sur tipo sensor. Ventas 1/este/20,2/este/20,3/sur/30. Estaciones para CSV: Este 2, Sur 3, Norte 0.

**Reto y entregables:** Entrega (1) INSERT RETURNING y cambio reversible de ubicación; (2) conteo de sensores y ranking por zona con desempate ID; (3) exporta con mínimo 2 mediante el patrón de filtro del capítulo 09, compara CSV con consulta preparada. No sobrescribas archivo.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 10–15 · Recuperación de catálogo cultural

**Escenario y datos:** Dos bases nuevas autorizadas, catálogo con datos 1/Libro/5,2/Póster/1,3/Revista/0. Tabla separada de materiales con titulo y contacto ficticio. Tres riesgos: apagón, borrado por error y consulta de otra sede.

**Reto y entregables:** Entrega (1) diseña permiso de lectura solo de titulo y prueba de contacto denegado; (2) respaldo, restauración en destino vacío y comparación de filas/total; (3) relaciona los tres riesgos con mecanismos de continuidad, copia y acceso remoto y explica límites.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## Rúbrica y seguimiento

Valora de 0 a 2 cada criterio: consulta/diseño correcto, comprensión y justificación, comprobación del caso límite, seguridad y autonomía (0: no demostrado; 1: parcialmente; 2: demostrado). Máximo 10. Ante una acción insegura o datos reales, detén la práctica aunque el resultado sea correcto. Repite los criterios incompletos pasadas 24 h; una semana después cambia el conjunto y en un mes resuelve un escenario distinto. Esta rúbrica orienta el aprendizaje; no acredita competencia profesional. Consulta las [rúbricas](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
