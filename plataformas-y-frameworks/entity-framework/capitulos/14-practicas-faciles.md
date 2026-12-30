# 14 · Prácticas fáciles

[← Capítulo 13 ](13-mide-rendimiento-y-prueba-reglas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Prácticas intermedias

Has recorrido las primeras piezas de EF6: entidades, contexto, persistencia, claves y reglas de modelo. Ahora tú tomas las decisiones. Los tres retos usan datos diferentes y empiezan en papel; solo usa un proyecto de práctica aislado si ya lo tienes preparado. No hay conceptos nuevos ni debes instalar nada.

### Antes de continuar

**Requisitos:** Capítulos 01–04. Vuelve a sus explicaciones según necesidad. Haz una predicción antes de abrir pistas o soluciones.

**Recupera sin mirar:** Qué diferencia hay entre una clase, una instancia, una clave y un contexto?

## Las piezas que vas a usar

- Una entidad representa un registro del dominio; su clave identifica una fila aunque el nombre coincida con otra. Contexto es la unidad con la que EF6 consulta y guarda cambios.
- El seguimiento detecta cambios, pero `Add` registra una incorporación pendiente; `SaveChanges` intenta persistirla. Una consulta independiente tras guardar comprueba el resultado, no solo el objeto existente en memoria.
- Las reglas de mapeo de capítulos 03–04 distinguen propiedad de columna y validación de longitud/campo obligatorio. No se cambia una base original para practicar.

## Del ejemplo a una hipótesis

**Predice primero:** Dos registros tienen nombre igual pero claves distintas. Si buscas por clave, pueden tratarse como una única fila? Qué evidencia necesitas para asegurar que una incorporación quedó guardada?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

Ejemplo de calentamiento independiente: catálogo ficticio T1(Id1, nombre Atlas), T2(Id2, nombre Atlas). Identidad por clave: son dos registros. Si añades T3 solo al contexto, el estado de memoria cambia, pero no se acredita persistencia hasta guardar y comprobar con contexto independiente. Si guardado falla, no declares que T3 existe en base. Cambia el nombre de T2: la identidad sigue siendo Id2. A partir de aquí resuelve con datos distintos sin copiar el calentamiento.

</details>

![Identifica clave → Predice cambios → Comprueba resultado](../assets/mapa-14.svg)

### Cuándo usarlo

Usa estos ejercicios como cierre inicial antes de los retos intermedios. El objetivo no es copiar comandos: explica tu propia decisión y muestra evidencia cuando haya entorno.

### Prácticas independientes

Entrega tus predicciones, la traza razonada y, si dispones de un laboratorio ya preparado, el resultado real por separado. No abras soluciones antes de intentar.

#### 1 · Fácil — Identifica la entidad

Tabla ficticia LIBRO: Id21 título Río, Id22 título Río, Id23 título Mar. Selecciona el registro Id22 y describe qué pasa si su título cambia a Sol.

**Aceptación:** Conserva identificación única aunque coincida título; indica filas no afectadas.

#### 2 · Intermedia — Comprueba persistencia

Catálogo de práctica contiene Id31 e Id32. Añades Id33 al contexto sin guardar; luego imagina un guardado correcto y una lectura con otro contexto. Dibuja tres estados y uno alternativo de error.

**Aceptación:** Separa memoria y persistencia y explica cómo compruebas la incorporación.

#### 3 · Difícil — Valida un modelo

La propiedad Codigo se mapea a columna codigo de tabla PRODUCTO. Regla de práctica: no nulo, máximo 4 caracteres. Clasifica null, «AB12», «AB123», «X». No cambies ninguna base.

**Aceptación:** Distingue propiedad/columna e incluye borde exacto, exceso y ausencia.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Id2 e Id3 comparten nombre Luz: cambia Id3 a Nube.
- **7 días:** Se añade Id9, falla el guardado: qué puedes afirmar sobre la base?
- **30 días:** Regla longitud máxima 3 y no nulo: clasifica null, ABC y ABCD.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-14).

El repaso acumulativo del módulo comienza después de completar y evaluar el tramo correspondiente. No adelantes ese intervalo.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [Mapeo de propiedades EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/types-and-properties) · [Pruebas EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/testing/mocking).

[← Capítulo 13 ](13-mide-rendimiento-y-prueba-reglas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Prácticas intermedias
