# Evaluaciones acumulativas · mysql

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## 01–04 · Catálogo de víveres

**Escenario y datos:** Confirma contexto autorizado en MySQL. Crea en un esquema nuevo desechable tabla víveres con id, nombre VARCHAR(60), precio DECIMAL(7,2) NULL y recibido DATETIME(3); datos 1/Pan/15.50, 2/Agua/0.00, 3/Jugo/NULL, 4/Pan integral/15.50; usa 2026-12-27 08:00:00.125 como fecha ficticia.

**Reto y entregables:** Entrega (1) identificación de servidor/base y motivo para conservar DECIMAL y NULL; (2) primera página de dos productos cuyo nombre empieza por Pan, ordenados por precio e ID; (3) añade columna nota opcional y comprueba que los cuatro registros permanecen.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 05–09 · Taller de bicicletas

**Escenario y datos:** Clientes 1/Luisa,2/Noé,3/Ana; pedidos 1/1/25.00,2/1/15.00,3/2/10.00; hora de pedido de prueba 2026-12-27 03:30 UTC; fichas JSON 1 con banco B-1, 2 sin banco. Usa tablas del modelo del capítulo correspondiente.

**Reto y entregables:** Entrega (1) informe de conteos e importe por cliente con cero; (2) conversión de instante a UTC−04 y su día; (3) consulta preparada de ficha con y sin banco, y ensayo de cambio de pedido dentro de transacción que reviertes. Conserva SQL fijo y estado de datos.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## 10–15 · Recuperación de existencias

**Escenario y datos:** Dos bases de laboratorio nuevas y vacías; catálogo con productos 1/Manzana,2/Pera; movimientos 1/1/3,2/2/2,3/1/4. Motor InnoDB y clave externa. Caso de papel si no hay servidor autorizado.

**Reto y entregables:** Entrega (1) verifica base y definición; (2) vuelca a archivo nuevo, restaura destino vacío, compara filas y totales; (3) diseña lector limitado a catálogo con prueba positiva y negativa sobre movimientos. No concedas permiso global ni sobrescribas copia.

**Aceptación:** cada resultado debe justificarse, ser reproducible con los datos indicados y contrastar al menos un caso límite. Incluye la explicación de un error posible y cómo lo comprobarías sin alterar datos válidos.

## Rúbrica y seguimiento

Valora de 0 a 2 cada criterio: consulta/diseño correcto, comprensión y justificación, comprobación del caso límite, seguridad y autonomía (0: no demostrado; 1: parcialmente; 2: demostrado). Máximo 10. Ante una acción insegura o datos reales, detén la práctica aunque el resultado sea correcto. Repite los criterios incompletos pasadas 24 h; una semana después cambia el conjunto y en un mes resuelve un escenario distinto. Esta rúbrica orienta el aprendizaje; no acredita competencia profesional. Consulta las [rúbricas](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
