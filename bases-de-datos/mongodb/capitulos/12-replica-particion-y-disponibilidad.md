# 12 · Réplica, partición y disponibilidad

[← Capítulo 11](11-conecta-una-aplicacion-y-distingue-resultados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Autenticación, autorización y TLS

## Antes de empezar: recupera y anticipa

Un archivo comunitario necesita seguir atendiendo si un equipo deja de responder; otro equipo tiene tantos documentos que una sola máquina se queda corta. Son problemas distintos. Recupera [identidad de documento](06-modela-colecciones-e-inspecciona-metadatos.md), [índices](08-indices-y-planes-de-consulta.md) y [resultado de aplicación](11-conecta-una-aplicacion-y-distingue-resultados.md). La práctica es una simulación de papel de arquitectura: no detengas ni configures equipos.

## Las piezas antes de escribir código

- Una réplica conserva copias de datos, mientras que particionar (sharding) reparte subconjuntos de datos; ambos pueden combinarse. Un conjunto de réplicas de tres miembros votantes que tienen datos permite elegir primario si hay mayoría (dos de tres) y candidato elegible. El primario recibe escrituras; secundarios replican de forma asíncrona. No asumimos copia instantánea.
- Elección: si se pierde el primario, los miembros elegibles y comunicados pueden elegir otro. Sin mayoría no se elige primario; incluso con mayoría hay pausa posible, no garantía de disponibilidad permanente. No es una receta para configurar producción.
- Una clave de partición decide a qué fragmento (shard) pertenece un documento. `mongos` enruta consultas y operaciones; los servidores de configuración conservan metadatos. En papel usemos dos rangos de IDs, no una distribución real.
- Un respaldo es una copia recuperable de un estado anterior. Réplicas también pueden propagar un borrado; no aseguran recuperación histórica. No confundas cantidad de copias con cantidad de documentos distintos.

## Observa, predice y comprueba

Modelo de papel con tres miembros A,B,C, todos elegibles y votantes; A primario. Si A cae y B,C siguen comunicados, predice si hay mayoría. Si después C cae, predice de nuevo. En un segundo dibujo, fragmento X recibe ID menor que 50 y Y recibe ID desde 50, con documentos 10,49,50 y 70. Predice dónde cae cada ID y si una consulta por 50 puede dirigirse a un solo rango.
<details><summary>Resultados de la traza</summary>

B,C forman mayoría y pueden elegir primario tras la pausa. B solo no forma mayoría. X: 10,49; Y: 50,70. Una consulta por igualdad de clave 50 se dirige al rango Y en este modelo; una sin clave puede necesitar varios fragmentos.

</details>

Cambia la caída de A por pérdida de enlace entre A y los otros dos. En el modelo, el lado de dos conserva la mayoría. No prometas escrituras inmediatamente. Si el catálogo tiene una eliminación accidental, ninguna de las dos técnicas sustituye un respaldo recuperable. Diagnóstico: si alguien cuenta seis copias como seis documentos, revisa la identidad y distingue copia de fragmento.

<details><summary>Mapa visual después de tu predicción</summary>

![Copias → Mayoría → Rangos de IDs](../assets/12-recorrido.svg)

</details>

## Tres retos independientes

Usa únicamente los datos de cada caso. Registra primero tu predicción y su motivo. Entrega tus instrucciones o traza, resultado observado si hay entorno y justificación. No reutilices datos de otro reto.

### Fácil

Tres miembros D,E,F elegibles; D primario. D no responde y E,F comunican; después solo E. Entrega dos estados con número de votos disponibles y decisión. Aceptación: no confundes mayoría con tener algún nodo.

### Intermedia

Fragmentos X con IDs menores que 100, Y desde 100. Documentos 99,100,101,20. Traza asignación y consulta por 100 frente a consulta sin clave. Aceptación: contempla exactamente 100 y 101; explica el papel de mongos sin confundirlo con almacenamiento.

### Difícil

Un catálogo declara tres copias de cada uno de los IDs 7 y 8 y pierde primario; quedan dos miembros comunicados. Una propuesta elimina ID 7 por accidente y otra pretende aumentar capacidad sin duplicar catálogos. Entrega decisiones separadas para disponibilidad, capacidad y recuperación histórica. Aceptación: cuenta dos documentos, seis copias; plantea respaldo para borrado y partición para repartir carga, no confunde mayoría con garantía inmediata.

[Pistas progresivas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 aún no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Esta escala no es una nota sobre 100; si no tienes motor, registra ejecución pendiente.

- **24 h:** Tres votos, solo uno comunicado: decide si puede elegirse primario.
- **7 días:** Clave límite 30, IDs 29,30,33; asigna a X (<30), Y (>=30).
- **30 días:** Dos IDs replicados tres veces y uno eliminado: identifica por qué seis copias no son seis registros ni respaldo histórico.

Consulta las claves de recuperación en la rectificación solo después de tu intento.

**Pausa de módulo 3 (09–12):** [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-3). Intenta sin ayuda, conserva tus pruebas, aplica la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y refuerza desde el [capítulo 09](09-operaciones-por-lotes.md). Los intervalos acumulativos empiezan después de cerrar el módulo; no sustituyen los repasos individuales.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/12-rectifica-tu-solucion.md#contraprueba-de-diseño) describe el alcance. El aprendizaje con estudiantes aún no se ha medido.

[Replicación](https://www.mongodb.com/docs/manual/replication/) · [Primario](https://www.mongodb.com/docs/manual/core/replica-set-primary/) · [Sharding](https://www.mongodb.com/docs/manual/sharding/)

[← Capítulo 11](11-conecta-una-aplicacion-y-distingue-resultados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Autenticación, autorización y TLS
