# Evaluaciones acumulativas · Entity Framework 6 desde cero

[← Capítulos](../capitulos/README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Resuelve con un archivo o esquema propio, antes de abrir [criterios de rectificación](EVALUACIONES-RECTIFICACION.md). Combina los conceptos de cuatro capítulos; entrega casos ejecutados o predicciones claramente marcadas, un error diagnosticado y explicación de tus decisiones.

<a id="modulo-1"></a>

## Módulo 1

**Inventario local de señales · capítulos 01–04**

Diseña entidad Material con clave Numero explícita, propiedad Clave de máximo 4 y obligatoria; tabla y columna personalizadas. En LocalDB desechable prueba «A123», «ABCDE» y null; guarda solo las válidas y recupera desde contexto nuevo. Si no tienes entorno, entrega diagrama anotado y predicciones.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra autonomía 0–4 aparte de la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

**Recorrido:** [cierre del módulo](../capitulos/04-define-reglas-con-fluent-api.md) · [refuerzo desde capítulo 01](../capitulos/01-distingue-entidad-contexto-y-orm.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](EVALUACIONES-RECTIFICACION.md#modulo-1). Continúa con [capítulo 05](../capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) cuando puedas resolverlo sin instrucciones completas.

**Criterios discriminantes y datos completos:** Define tabla MaterialesLab, columna Rotulo para Clave, Numero clave. Prueba adicional "ABCD" (exactamente cuatro) y "A" (menos de cuatro); guarda válidas con distintos Numero. Registra esquema y recuento de contexto separado. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-1"></a>

### Recuperación del módulo 1

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Etiqueta obligatoria de máximo 3: dibuja un objeto "AB", uno null, uno "ABCD". Explica cómo se distingue validar, confirmar y recuperar desde mismo catálogo.

- **7 días:** Modelo Equipo, Id clave, Etiqueta obligatoria máximo 3. Prueba "A","ABC","ABCD",null. Recupera desde contexto nuevo solo válidas.
- **30 días:** Un catálogo admite "MAPA2" en Rotulo requerido de máximo 4 y null; claves Numero. Inspecciona modelo/validación, corrige y prueba "MAPA", "M", "MAPA2", null.

[Rectifica luego de intentar las actividades](EVALUACIONES-RECTIFICACION.md#recuperacion-1).

<a id="modulo-2"></a>

## Módulo 2

**Catálogo de cursos ficticio · capítulos 05–08**

Dibuja una sala con dos recursos y otra sin ellos, relación opcional de ficha, y vínculos de participantes con cursos. En catálogo desechable, registra dos filas, diseña migración opcional y lee Up/Down; no la apliques sin respaldo comprobado. Proyecta nombre y compara seguimiento con contexto nuevo.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra autonomía 0–4 aparte de la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si falla algún criterio esencial, repite después de 24 h con datos distintos.


**Recorrido:** [cierre del módulo](../capitulos/08-consulta-proyecta-y-distingue-seguimiento.md) · [refuerzo desde capítulo 05](../capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](EVALUACIONES-RECTIFICACION.md#modulo-2). Regresa a la portada y revisa los requisitos del próximo tramo previsto en el Plan Maestro.

**Criterios discriminantes y datos completos:** Fija datos: Sala A Id 1 con recursos R1 y R2 y ficha; B Id 2 sin recursos ni ficha; participantes P1 y P2, cursos C1 y C2, vínculos P1/C1, P1/C2, P2/C2. Añade propiedad Ubicacion opcional en copia; proyecta R1/R2 como títulos, consulta normal y AsNoTracking desde contextos limpios. Considera clave foránea 99 inexistente antes de guardar. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-2"></a>

### Recuperación del módulo 2

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Una sala tiene un recurso, otra ninguno. Explica qué representa la clave foránea y qué ocurre al consultar solo título vs entidad seguida.

- **7 días:** Salas X,Y con 1 y 0 recursos; ficha solo X; P1 entra a dos cursos. Dibuja vínculos, verifica recurso con FK desconocida antes de guardar y compara consulta escalar vs normal.
- **30 días:** Una tarea solicita añadir Nota nullable a dos filas. La migración propone quitar Descripcion, aunque ficha existe. Define decisión, prueba de restauración, script correcto y verificación tras consulta independiente.

[Rectifica luego de intentar las actividades](EVALUACIONES-RECTIFICACION.md#recuperacion-2).


Usa las recuperaciones concretas de cada módulo, al completar el tramo correspondiente. No se declara dominio profesional o aprendizaje demostrado hasta evaluación real.


**Evaluación acumulativa:** [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) con criterios esenciales de funcionamiento, protección de datos y seguridad; 80/100 orientativo, no se aprueba sin cumplirlos. Registra grado de ayuda 0–4 aparte y repite caso equivalente si falta dominio.

<a id="modulo-3"></a>

## Módulo 3 · Cambios, relaciones y rendimiento en EF6 (09–13)

**Caso de préstamo ficticio.** La base de práctica contiene salas A (Id1), B (Id2) y C (Id3); recursos R1 y R2 pertenecen a A, R3 pertenece a C. B no tiene recursos. A y C comparten ubicación valor «Norte» y B tiene «Sur». Hay artículos P1 stock 1, P2 stock 3 y P3 stock 5. El proveedor X documenta EF6/Framework 4.8 y lectura; Y documenta solo EF Core; Z EF6/4.8 con lectura y transacciones documentadas, versión real sin probar. En una transacción de prueba se intenta guardar un préstamo y bajar stock; falla el segundo guardado, y el laboratorio permite revertir. Dos trazas de consulta ficticias: A lista salas y ejecuta tres comandos posteriores de recursos; B carga anticipadamente en un comando.

Sin mirar soluciones:

1. Predice el resultado de revertir la transacción, y cómo comprobarlo con contexto nuevo.
2. Representa todas las salas con sus recuentos; explica el peligro de perder una sala sin hijos.
3. Distingue identidad de sala y valor de ubicación, sin fusionar claves.
4. Elige el proveedor candidato para investigar lectura y transacciones, y qué falta para validarlo.
5. Consulta stock mínimo 3, luego 6; reconoce el efecto de cambiar >= por >. Compara comandos de trazas A/B solo si conservan los mismos resultados. Diseña prueba unitaria y prueba integración, indicando qué evidencia no se obtiene sin motor.

**Criterios esenciales:** la transacción no deja un cambio parcial acreditado; los tres padres y sus recuentos se conservan; la identidad no se agrupa por valor; no se acredita proveedor por nombre; la frontera igual y consulta vacía son correctas; la comparación conserva resultados y diferencia una regla en memoria de integración. Usa la [rúbrica común de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md), con 80/100 orientativo y todos los esenciales. Anota autonomía 0–4 aparte. No corresponde dar una ejecución pendiente por realizada.

**Recorrido:** [cierre](../capitulos/13-mide-rendimiento-y-prueba-reglas.md) · [refuerzo 09](../capitulos/09-gestiona-cambios-estados-y-transacciones.md) · [pistas](EVALUACIONES-PISTAS.md#modulo-3) · [rectificación](EVALUACIONES-RECTIFICACION.md#modulo-3).

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

Cuenta los intervalos desde que completas todos los capítulos del módulo y su evaluación. No empieces el reloj antes.

- **24 h:** Salas X con un recurso, Y con cero; dibuja ambos resultados y compara un comando contra tres comandos.
- **7 días:** Stock 0, 4, 9 y umbral 4. Predice >= y > y explica qué debe registrar una prueba de integración para el proveedor.
- **30 días:** En una transacción se guarda una devolución y falla la modificación de stock. Diseña reversión y consulta independiente; dos salas comparten ubicación y una no tiene recursos. Indica cómo verificar que no se pierda ninguna identidad.

[Rectifica después de intentar](EVALUACIONES-RECTIFICACION.md#recuperacion-3).
