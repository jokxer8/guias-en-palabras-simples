# 16 · Prácticas avanzadas

[← Capítulo 15](15-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Fin del recorrido base:** conserva tu evidencia y vuelve al [Plan Maestro](../PLAN-MAESTRO.md).

Último tramo del recorrido base de EF6. Una entrega útil no se reduce a que un programa compile: necesita un modelo coherente, un proveedor compatible y pruebas que detecten errores. Diseña y documenta soluciones con casos nuevos, sin confundir modelos en papel con EF6 ejecutado.

### Antes de continuar

**Requisitos:** 11–13 y repaso de 05,08–10; entorno Windows/EF6 solo si ya está preparado.

**Recupera sin mirar:** Qué falta para afirmar que un modelo generado coincide con la base y que la consulta funciona?

## Las piezas que vas a usar

- Database First lee esquema de copia para generar modelo (11). Un tipo complejo representa un conjunto de valores, no una entidad de identidad independiente. Comprueba las filas y claves antes de agrupar.
- Proveedor EF6 requiere compatibilidad de versión, runtime y contrato (12); una biblioteca ADO.NET o EF Core no la acredita por sí sola.
- Mide solo consultas equivalentes, casos de límite y vacío, registra esperado/observado y entorno (13). Un doble de prueba de regla no sustituye una prueba con base auténtica; una lectura en papel no equivale a ejecutar EF6.

## Del ejemplo a una hipótesis

**Predice primero:** Un modelo genera dos oficinas con igual ubicación pero Id distintos. ¿Puede agruparlas como una sola sin perder identidad? Un proveedor dice «compatible con EF Core», ¿basta para EF6?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

Oficinas ficticias Id1 y 2, ambas zona Sur y código 0. Ubicación puede ser valor complejo, la clave distingue entidades. Si una consulta entrega una oficina en vez de dos, no compares rapidez todavía. Ficha propuesta: proveedor sin soporte EF6 explícito → investigación pendiente; no instalar. Si preparas una prueba de regla, conserva datos esperados antes de comparar; una prueba de integración necesita proveedor y base real de laboratorio.

</details>

![Inspecciona esquema y claves → Elige proveedor con evidencia → Prueba regla y documenta](../assets/mapa-16.svg)

### Cuándo usarlo

Para cerrar fundamentos y preparar mantenimiento. No atribuye competencia profesional ni certifica un proyecto ejecutado.

### Prácticas independientes

Conserva predicción, decisión, datos y comprobación razonada; si tienes entorno autorizado, anota por separado versión, ejecución y salida. No uses producción ni mires soluciones antes de intentar.

#### 1 · Fácil — Modelo desde copia

Tabla Oficina(Id entero clave, Zona texto, Piso entero), filas (7,Norte,0),(8,Norte,0),(9,Sur,2). Tabla Puesto(Id clave, OficinaId FK), filas (31,7),(32,9). Propón entidades y posible tipo complejo Ubicacion(Zona,Piso); reporte Id y recuento.

**Aceptación:** Tres claves, piso 0 conservado y padre vacío; no alterar original ni prometer mapeo automático.

#### 2 · Intermedia — Compatibilidad de proveedores y consultas

Proyecto ficticio Framework 4.8/EF6. Fichas: P1 dice ADO.NET únicamente; P2 dice EF Core únicamente; P3 declara EF6 6.x Framework 4.8 y motor de prueba M; P4 solo dice EF6 para .NET 8. Para M selecciona candidato y diseña una prueba con catálogo artículos (4,0),(5,2),(6,2), consulta cantidad >=2, luego >=3.

**Aceptación:** Descarta fichas insuficientes, conserva empate y vacío; no instala ni afirma ejecución.

#### 3 · Difícil — Entrega y contraprueba

Base de laboratorio propuesta Orden(Id clave,Cantidad entero) filas (70,0),(71,4),(72,5),(73,4). Requisito informe solo Id y Cantidad de >=4, orden por Id. Diseña una traza variando el mínimo aceptado: 4, 5, 6 y 0; compara consulta proyección y carga completa; revisa si una traza de colega devuelve solo 72. Prepara evidencia, lista de pasos y límites.

**Aceptación:** Predicciones exactas, prueba falsa rechazada, igualdad de resultados antes de medir, sin tiempos inventados.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno y repetición aparte.

- **24 h:** Dos oficinas Id1 e Id2, piso 0 compartido: ¿cuántas entidades?
- **7 días:** Proveedor solo EF Core y otro EF6/4.8 con motor correcto: ¿qué compruebas?
- **30 días:** Filas (1,0),(2,3),(3,3), informe >=3 devuelve solo 2. ¿Qué reparación y prueba?

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-16).

## Cierre de la guía base

Reúne tus entregables de capítulos 14–16 y las [evaluaciones acumulativas](../practicas/EVALUACIONES-ACUMULATIVAS.md). Aplica [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md); vuelve al [módulo 3](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) si necesitas refuerzo y repite los retos con sus datos alternativos. No hay nuevo módulo ni aprendizaje certificado por publicación.

[Pistas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución específica y aprendizaje observado pendientes.

Fuentes: [Database First EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/designer/workflows/database-first) · [Proveedores EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/providers/) · [Pruebas EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/testing/mocking).

[← Capítulo 15](15-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Fin del recorrido base:** conserva tu evidencia y vuelve al [Plan Maestro](../PLAN-MAESTRO.md).
