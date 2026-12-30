# 13 · Mide rendimiento y prueba reglas

[← Capítulo 12 ](12-distingue-proveedores-y-mapeos-avanzados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 14](14-practicas-faciles.md)

Dos consultas de un catálogo pueden devolver los mismos nombres, pero trasladar distinta cantidad de datos o provocar más viajes a la base. Aprenderemos a medir sin confundir rapidez con corrección y a separar pruebas de regla de pruebas con proveedor EF6.

### Antes de continuar

**Requisitos:** Capítulos 08–12: proyección, seguimiento, transacciones, relaciones y proveedores. Los datos son ficticios; no necesitas conectar un motor para hacer la traza.

**Recupera sin mirar:** Qué información aportan Include y AsNoTracking, y qué no garantizan?

## Las piezas que vas a usar

- Rendimiento se compara con la misma regla, conjunto de datos y resultados, versión, equipo y condiciones. El calentamiento prepara cachés y construcción del modelo; separa la primera ejecución de varias repeticiones posteriores. Registra tiempos, número de comandos y filas/campos devueltos; no extrapoles una cifra ficticia al sistema real.
- Proyectar con `Select` pide las propiedades necesarias; `AsNoTracking` sirve para consultas de entidades de solo lectura en EF6. No implica automáticamente menos comandos ni cambia la regla. `Include` puede evitar viajes repetidos al recorrer relaciones, pero puede aumentar los datos transferidos. Inspecciona `Database.Log` en un laboratorio autorizado y no registres datos privados.
- En una consulta `Where(p => p.Stock >= minimo)`, `p` representa cada producto, `=>` expresa la regla, `.` obtiene una propiedad y `>=` incluye igualdad; `>` la excluye. `Select(p => p.Nombre)` proyecta solo el nombre. `ToList()` materializa la consulta; su ejecución no ocurre al definir por sí sola la expresión.
- Una prueba unitaria comprueba una regla aislada (por ejemplo con colección en memoria). Una prueba de integración EF6 comprueba la traducción, conexión y resultados usando proveedor y base desechable reales. LINQ en memoria no certifica traducción SQL; registra ambos niveles por separado.

## Del ejemplo a una hipótesis

**Predice primero:** Producto A stock 4, B stock 5, C stock 8, D stock 0; mínimo 5. Qué nombres devuelve >=? Qué sucede si reemplazas por >?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

~~~csharp
var nombres = contexto.Productos
    .Where(p => p.Stock >= minimo)
    .Select(p => p.Nombre)
    .ToList();
~~~

`var` deja que C# determine el tipo a partir de la expresión; no significa «sin tipo». Fragmento EF6 para un modelo ya definido, no ejecutado aquí. Con los cuatro productos anteriores, devuelve B y C (sin prometer orden). La versión > devuelve solo C: no es válida aunque sea más rápida. Si el mínimo es 9, devuelve una colección vacía, no un producto con stock cero. Para comparar dos consultas, verifica primero resultados por identidad y orden si se exige; define después una serie corta de repeticiones con contexto nuevo y misma condición, registra cada medición y los comandos. Los tiempos se dejan en blanco hasta ejecutar EF6. No se confunde el modelo de prueba en memoria con el motor real.

</details>

![Regla y datos → Resultado correcto → Medición repetible](../assets/mapa-13.svg)

### Cuándo usarlo

Al investigar consultas lentas o regresiones en sistemas EF6 existentes. Conserva la regla, compara con base desechable y registra versiones de Framework, EF6 y proveedor.

### Prácticas independientes

Entrega tus predicciones, la traza razonada y, si dispones de un laboratorio ya preparado, el resultado real por separado. No abras soluciones antes de intentar.

#### 1 · Fácil — Detecta límite

Productos Id1 stock 0; Id2 3; Id3 4; Id4 7. Umbral 4, luego 8. Escribe lista de identidades y contrasta > frente a >=.

**Aceptación:** Incluye valor de frontera, distingue vacío de cero y detecta mutación.

#### 2 · Intermedia — Compara consultas

Registro ficticio: tres salas S1 dos recursos, S2 ninguno, S3 uno. A: un comando lista salas, tres comandos cargan recursos; B: un comando con carga anticipada. Dibuja resultados y plan de medición, sin asignar tiempos.

**Aceptación:** Compara los mismos padres e hijos incluidos vacíos y contabiliza comandos sin declarar rendimiento real.

#### 3 · Difícil — Diseña dos pruebas

Regla de stock mínimo 2. Base desechable ficticia: Id 11 stock 1; Id12 stock 2; Id13 stock 9. Diseña prueba unitaria y prueba integración por identidad, y una consulta de control con umbral 10.

**Aceptación:** El diseño distingue traducción real de regla en memoria y tiene caso límite/ausente.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Stocks 1,5,6 y umbral 5: compara >= y >.
- **7 días:** Padres con 0 y 2 hijos: diseña comprobación de carga que no elimine el vacío.
- **30 días:** Compara dos propuestas de consulta con resultados distintos aunque la segunda use menos comandos.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-13).

### Cierre del módulo 3

Ya puedes intentar la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3), consultar las [pistas del módulo](../practicas/EVALUACIONES-PISTAS.md#modulo-3) y comprobar tu resolución en la [rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-3). Si un criterio esencial falla, vuelve al [capítulo 09](09-gestiona-cambios-estados-y-transacciones.md), practica el caso correspondiente y repite. Utiliza la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y comienza la [recuperación del módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-3) solo después del cierre y de realizar la evaluación.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [Rendimiento EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/performance/perf-whitepaper) · [Pruebas con dobles EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/testing/mocking).

[← Capítulo 12 ](12-distingue-proveedores-y-mapeos-avanzados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 14](14-practicas-faciles.md)
