# Evaluaciones acumulativas · sql-server

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## 01–04 · Ventanilla de repuestos

**Escenario y datos:** Instancia de laboratorio; datos 1/Piñón/10.00,2/Tuerca/10.00,3/Cable/15.50,4/Arandela/“por revisar”. Recepción 2026-12-27 y plazo 2 días.

**Reto y entregables:** Entrega (1) versión/base y conversión de importes Unicode con TRY_CONVERT; (2) lista de importes válidos ordenada por precio/ID, dos páginas de dos; (3) fecha de vencimiento y clasificación de controles 28,29,30 dic. Trabaja con VALUES y DECLARE según la lección.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 05–09 · Solicitudes de reparación

**Escenario y datos:** Áreas 1/Recepción,2/Taller,3/Archivo; tickets 1/1,2/1,3/2. Lote de consumos 1 Papel/3,2 Papel/2,3 Tinta/4; representaciones JSON y XML equivalentes de esos IDs e importes. Caso de papel para secuencias e índices si falta laboratorio autorizado.

**Reto y entregables:** Entrega (1) bosquejo de tabla de órdenes con IDENTITY y comprobante único generado por SEQUENCE; (2) conteo por área incluyendo cero; (3) compara JSON/XML, agrupa lote por material mediante patrón del procedimiento y describe comparación de lectura con índice sin inventar rendimiento.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 10–15 · Existencias del almacén

**Escenario y datos:** Base de laboratorio nueva; piezas 1/Cable/6,2/Tuerca/4,3/Fusible/0. Una operación ficticia mueve 2 unidades de Cable a Tuerca. Rol de lectura solo de código y existencias.

**Reto y entregables:** Entrega (1) ensayo de cambio y ROLLBACK con cantidades iniciales/finales; (2) diseño de backup nuevo, VERIFYONLY, FILELISTONLY y restauración en otra base; (3) vista limitada y pruebas positiva y negativa con cuenta de laboratorio, sin usar administrador ni producción.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## Rúbrica y seguimiento

Valora de 0 a 2 cada criterio: consulta/diseño correcto, comprensión y justificación, comprobación del caso límite, seguridad y autonomía (0: no demostrado; 1: parcialmente; 2: demostrado). Máximo 10. Ante una acción insegura o datos reales, detén la práctica aunque el resultado sea correcto. Repite los criterios incompletos pasadas 24 h; una semana después cambia el conjunto y en un mes resuelve un escenario distinto. Esta rúbrica orienta el aprendizaje; no acredita competencia profesional. Consulta las [rúbricas](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
