# 04 · Actualiza documentos con operadores

[← Capítulo 03](03-filtra-documentos-y-proyecta-campos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Usa mongosh conectado a un motor desechable autorizado. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Sin consultar el capítulo anterior: Cómo identificas exactamente una ficha? Qué significa disponibilidad? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** updateOne recibe filtro y documento de operadores; $set asigna campo, $inc suma una cantidad; matchedCount distingue coincidencia, modifiedCount distingue cambio.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

La biblioteca registra un préstamo y necesita disminuir las existencias de un libro. No quiere sustituir la ficha completa ni modificar todos los libros por equivocación. Hoy vas a cambiar únicamente los campos de una ficha y a comprobar la operación.

## ¿Por qué?

Una escritura sin criterio puede modificar una ficha distinta de la prevista; repetir un incremento también cambia el resultado. Antes de escribir, observa el documento.

## ¿Para qué?

Actualizar un documento identificado, asignar un valor concreto e incrementar o reducir una cantidad existente.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Consulta inicial, actualización de una ficha y lectura del resultado.](../assets/04-recorrido.svg)

</details>

### Las piezas antes de modificar

- `updateOne(filtro, cambios)` recibe dos documentos separados por coma; modifica como máximo uno que cumpla el filtro. Si varios cumplen, no des por hecho cuál se eligirá; aquí usamos `_id` único para identificarlo.
- `$set` establece el valor de un campo; si no existe, puede crear el campo. `$inc` suma una cantidad al valor numérico previo. El signo menos de `-1` indica que se suma una cantidad negativa y, por tanto, se reduce en uno. Las llaves anidadas agrupan los campos de cada operador; los dos puntos separan el campo y su valor.
- `$gte` del capítulo anterior permite exigir una cantidad mínima, además del identificador. `true` y `false` son valores lógicos sin comillas. El filtro con dos campos exige ambas condiciones.
- La respuesta de una escritura reconocida incluye `matchedCount` (documentos que coincidieron) y `modifiedCount` (documentos realmente modificados). `acknowledged` indica si se reconoció la escritura; no significa por sí solo que una ficha haya cambiado. El valor por defecto de upsert es falso: no se crea una ficha si no hay coincidencias.

### Paso 1: crea una ficha desechable

En mongosh ya conectado al entorno de laboratorio, verifica:

```javascript
use biblioteca_lab
db.getName()
show collections
```

Si prestamos_lab ya existe, utiliza otra colección nueva de práctica y ajusta su nombre en cada instrucción. No repitas una escritura sin verificar su estado.

```javascript
db.prestamos_lab.insertMany([
  { _id: 401, titulo: "Barco de papel", copias: 2, revisado: false },
  { _id: 402, titulo: "Luna de cristal", copias: 1, revisado: false }
])
db.prestamos_lab.find({ _id: 401 })
```

La ficha 401 comienza con dos copias. Predice qué cantidad tendrá tras prestar una.

### Paso 2: realiza un cambio puntual

```javascript
db.prestamos_lab.updateOne(
  { _id: 401, copias: { $gte: 1 } },
  { $inc: { copias: -1 }, $set: { revisado: true } }
)
db.prestamos_lab.find({})
```

<details>
<summary>Abre después de registrar tu predicción</summary>

Con la ficha inicial intacta se espera matchedCount 1 y modifiedCount 1. La ficha 401 conserva el título, queda con una copia y revisado verdadero. La 402 permanece sin cambios. Esta actualización de un documento es atómica; la condición de cantidad evita prestar cuando ya no hay existencias. No equivale a una transacción para varios documentos.

</details>

### Paso 3: prueba una condición que no se cumple

```javascript
db.prestamos_lab.updateOne(
  { _id: 401, copias: { $gte: 10 } },
  { $inc: { copias: -1 } }
)
```

Esperamos cero coincidencias, cero modificaciones y ninguna ficha nueva. Si la cantidad fuera texto o nula, el operador de incremento puede fallar; revisa el tipo antes de escribir. No uses un filtro vacío para este ejercicio. Repetir el Paso 2 sí puede volver a reducir existencias; no lo uses como una comprobación. Para verificar, basta `find`.

## ¿Cuándo usarlo?

En inventarios, registros de disponibilidad y cambios de estado. Un incremento tiene efectos acumulativos; solo debes ejecutarlo cuando tienes una operación nueva que registrar.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Ficha ficticia 4 con 2 copias; resta una y consulta. | Consulta la ficha exacta y comprueba la cantidad tras la reducción. |
| Intermedio | Ficha _id 5 con estado pendiente; cambia a revisada dos veces, compara contadores. | La segunda actualización repetida se distingue por contadores de coincidencia y modificación. |
| Difícil | Dos fichas (_id 6, cantidad2), (_id 7, cantidad4); cambia cantidad de 6 en +2, intenta modificar 99 y compara ambas; no uses filtro vacío. | Se incrementa exclusivamente el ID elegido; el intento inexistente no cambia ninguno de los dos documentos. |

[Pistas progresivas](../practicas/04-pistas.md) · [Rectifica tus resultados](../practicas/04-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. updateOne recibe filtro y documento de operadores. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Con la colección del ejemplo tal como quedó al terminar, marca la ficha 402 como revisada sin cambiar la cantidad. Hazlo una vez y luego repite esa asignación para comparar contadores. Verifica que la ficha 401 sigue con una copia y la 402 también.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** referencias oficiales cotejadas; ejecución en MongoDB de laboratorio pendiente. Los resultados son esperados.

[updateOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateOne/) · [$set](https://www.mongodb.com/docs/manual/reference/operator/update/set/) · [$inc](https://www.mongodb.com/docs/manual/reference/operator/update/inc/)

[← Capítulo 03](03-filtra-documentos-y-proyecta-campos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Ficha 4 copias3: resta una.
- **7 días:** Ficha 5 pendiente: asigna revisada dos veces y compara matchedCount/modifiedCount.
- **30 días:** Dos fichas 6/2 y 7/4: incrementa 6 en 2 e intenta actualizar 99. Comprueba ambas.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Comprueba el módulo 1 antes de seguir

Ya exploraste Servidor, base, colección y documento; InsertMany, _id y filtro de tipo; Comparaciones y proyección; $set, $inc y contadores. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 01–04](../evaluaciones/EVALUACIONES.md#módulo-1) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](01-documentos-colecciones-y-conexion-local.md) · [Continuar después: capítulo 05](05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md)
