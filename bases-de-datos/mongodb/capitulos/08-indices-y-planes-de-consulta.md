# 08 · Índices y planes de consulta

[← Capítulo 07](07-agrupa-mediante-etapas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Operaciones por lotes

## Antes de empezar: recupera y anticipa

Usa mongosh conectado a un motor desechable autorizado. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Sin consultar el capítulo anterior: Qué diferencia hay entre resultado de consulta y costo de buscar? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** createIndex crea estructura de apoyo en colección propia; explain("executionStats") muestra plan y medidas; resultados y métricas son diferentes; un motor puede elegir escaneo.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una biblioteca consulta fichas de una sala repetidamente. Un índice es parecido a un catálogo que ayuda al motor a localizar documentos, pero no cambia los documentos encontrados. Ocupa espacio y exige mantenimiento cuando cambian datos.

## ¿Por qué?

Debemos distinguir el resultado de cómo el motor lo busca. Los índices pueden reducir el trabajo de búsqueda, aunque no siempre.

## ¿Para qué?

Crear un índice sencillo y comparar el resultado y el plan antes y después.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Consulta el plan, crea índice y compara métricas.](../assets/08-recorrido.svg)

</details>

### Las piezas antes del ejemplo

- `createIndex({ sala: 1 })` crea un índice ascendente por sala. El número 1 es la dirección del índice, no el número de fichas.
- `getIndexes()` lista índices existentes. El motor crea normalmente el índice de _id en una colección ordinaria.
- `find(filtro).explain("executionStats")` encadena explain al cursor mediante el punto. Los paréntesis reciben el modo y las comillas delimitan su nombre. Este modo solicita estadísticas de ejecución, no las fichas normales.
- COLLSCAN indica recorrido de colección e IXSCAN recorrido de índice; pueden aparecer anidados en árboles distintos según la versión. Una búsqueda por índice puede además leer documentos.
- nReturned cuenta resultados; totalDocsExamined documentos examinados y totalKeysExamined entradas de índice examinadas.

### Paso 1: busca antes del índice

Verifica la instancia local autorizada, base desechable y que fichas_indice_lab no exista. Cambia el nombre si existe, sin borrar nada.

```javascript
use biblioteca_indices_lab
db.getName()
show collections
```

```javascript
db.fichas_indice_lab.insertMany([
  { _id: 801, sala: "Norte", titulo: "Mapas" },
  { _id: 802, sala: "Sur", titulo: "Música" },
  { _id: 803, sala: "Norte", titulo: "Árboles" },
  { _id: 804, sala: "Oeste", titulo: "Agua" }
])
db.fichas_indice_lab.getIndexes()
db.fichas_indice_lab.find({ sala: "Norte" })
db.fichas_indice_lab.find({ sala: "Norte" }).explain("executionStats")
```

<details>
<summary>Comprueba después de predecir</summary>

Predice los identificadores esperados: 801 y 803, sin exigir orden. Registra las tres métricas y la etapa de búsqueda.

</details>

### Paso 2: crea el índice y repite

```javascript
db.fichas_indice_lab.createIndex({ sala: 1 })
db.fichas_indice_lab.getIndexes()
db.fichas_indice_lab.find({ sala: "Norte" })
db.fichas_indice_lab.find({ sala: "Norte" }).explain("executionStats")
```

Espera un índice adicional por sala y los mismos dos documentos. No impongas valores de métricas: el optimizador puede elegir otro plan aunque exista un índice. Verifica que campo e índice coincidan antes de atribuir errores al motor.

## ¿Cuándo usarlo?

En consultas repetidas donde hay una medición representativa. No indexes indiscriminadamente y recuerda el costo de almacenamiento y escritura. Cuatro fichas no prueban una mejora de rendimiento en producción.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | En cuatro fichas _id/categoria/sala (1/papel/Norte,2/tinta/Sur,3/papel/Sur,4/cartón/Norte), consulta categoría papel y registra IDs antes de índice. | Identifica los IDs y registra métricas de la consulta antes de crear índice. |
| Intermedio | Crea índice categoría en colección ficticia; compara IDs y métricas antes/después. | Compara los mismos resultados y mediciones antes y después, sin asumir plan específico. |
| Difícil | En colección nueva carga las mismas fichas e indexa categoria; compara filtro categoria papel y filtro sala Norte no indexado, anota claves/examinados/devueltos; explica si muestra mismo plan sin forzar ni modificar producción. | Distingue métricas de filtros indexados/no indexados y razona limitaciones sin cambiar producción. |

[Pistas progresivas](../practicas/08-pistas.md) · [Rectifica tus resultados](../practicas/08-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. createIndex crea estructura de apoyo en colección propia. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

En una colección nueva de cuatro repuestos, dos de categoría cable y dos distintas, compara identificadores y métricas antes y después de crear índice por categoria. Si el plan no cambia, explica por qué eso no demuestra que el índice sea inútil.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[createIndex](https://www.mongodb.com/docs/manual/reference/method/db.collection.createIndex/) · [cursor.explain](https://www.mongodb.com/docs/manual/reference/method/cursor.explain/)

[← Capítulo 07](07-agrupa-mediante-etapas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Operaciones por lotes


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Fichas 1 papel,2 tinta,3 papel,4 cartón; consulta papel y registra IDs.
- **7 días:** Índice categoría: compara mismo resultado y métricas explain executionStats.
- **30 días:** Filtro no indexado por campo sala en colección ficticia: compara examined/returned y explica métricas sin forzar plan.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Comprueba el módulo 2 antes de seguir

Ya exploraste upsert y eliminación puntual; Referencia por ID y metadatos; Pipeline, $match, $group y $sort; Índice y explain. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 05–08](../evaluaciones/EVALUACIONES.md#módulo-2) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)
