# 05 · Crea condicionalmente con upsert y elimina datos desechables

[← Capítulo 04](04-actualiza-documentos-con-operadores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Usa mongosh conectado a un motor desechable autorizado. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Sin consultar el capítulo anterior: Qué diferencia hay entre coincidencia y modificación? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** upsert true permite insertar si no coincide; $setOnInsert solo se aplica al insertar; deleteOne borra una coincidencia; usa exclusivamente ID confirmado en colección nueva.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Imagina que registras la disponibilidad de un puesto de lectura. Si la ficha existe, deseas actualizarla; si todavía no existe, deseas crearla. Más tarde retirarás una ficha ficticia que ya no necesitas.

## ¿Por qué?

Consultar y luego insertar como dos operaciones separadas puede llevar a competir por el mismo identificador. Una actualización condicional permite expresar una sola intención sin duplicar fichas.

## ¿Para qué?

Crear o modificar una ficha mediante su identificador y eliminar únicamente un registro de un ejercicio, comprobando los contadores.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Busca el identificador, actualiza o crea una ficha y comprueba antes de eliminar.](../assets/05-recorrido.svg)

</details>

### Las piezas antes de escribir

- `updateOne(filtro, cambios, opciones)` añade un tercer documento entre llaves al método conocido. La segunda coma separa las opciones de los cambios.
- `{ upsert: true }` habilita la creación si no existe un documento que cumpla el filtro. Con una coincidencia, solo actualiza ese documento. `true` es un valor lógico, no texto. Si solo filtras por igualdad de `_id`, ese identificador se incorpora a la ficha creada.
- `$set` asigna campos tanto al crear como al actualizar. `$setOnInsert` asigna campos únicamente cuando la operación crea una ficha; no cambia los campos de una ficha existente. El signo dólar identifica operadores de MongoDB. Las llaves internas agrupan los campos y los dos puntos separan nombres y valores.
- `upsertedCount` informa cuántos documentos se insertaron, `upsertedId` identifica la inserción cuando existe; `matchedCount` y `modifiedCount` ya los conoces.
- `deleteOne(filtro)` elimina como máximo un documento coincidente. `deletedCount` indica cuántos desaparecieron. No equivale a archivar: la eliminación es permanente para esa colección. Nunca uses un filtro vacío ni un campo que pueda identificar varias fichas en este ejercicio.

### Paso 1: comprueba el lugar

En mongosh conectado únicamente a tu instancia desechable:

```javascript
use puestos_upsert_lab
db.getName()
show collections
```

Confirma que la base y la colección sean nuevas, de uso exclusivo de esta práctica. Si la colección puestos_lab existe, para y elige otra nueva; cambia su nombre en todas las instrucciones. No borres nada para preparar el ejemplo.

### Paso 2: crea cuando falta

```javascript
db.puestos_lab.updateOne(
  { _id: 501 },
  { $set: { disponible: true }, $setOnInsert: { sala: "Norte" } },
  { upsert: true }
)
db.puestos_lab.find({ _id: 501 })
```

<details>
<summary>Comprueba después de predecir</summary>

Predice qué ocurrirá si no hay una ficha 501. Espera una inserción (upsertedCount 1), cero coincidencias previas y una ficha con sala Norte y disponible verdadero.

</details>

### Paso 3: modifica sin recrear

```javascript
db.puestos_lab.updateOne(
  { _id: 501 },
  { $set: { disponible: false }, $setOnInsert: { sala: "Sur" } },
  { upsert: true }
)
db.puestos_lab.find({ _id: 501 })
```

Ahora espera una coincidencia y una modificación, ninguna inserción. La sala debe seguir siendo Norte: la parte exclusiva de la inserción no actúa. Mantener el filtro por identificador único impide que confundamos fichas; ante concurrencia pueden existir conflictos de escritura que debes gestionar, no se garantiza un éxito sin errores.

### Paso 4: elimina solo tu ficha ficticia

Primero revisa que la única ficha seleccionada sea 501 y que sea de este ejercicio. Si no coincide exactamente con lo esperado, no elimines.

```javascript
db.puestos_lab.find({ _id: 501, disponible: false })
db.puestos_lab.deleteOne({ _id: 501, disponible: false })
db.puestos_lab.find({ _id: 501 })
```

<details>
<summary>Abre después de registrar tu predicción</summary>

Se espera deletedCount 1 y ninguna ficha 501. Si repites la eliminación, espera cero. Si el filtro no coincide, detente y revisa la ficha, no amplíes la condición para forzar el resultado.

</details>

## ¿Cuándo usarlo?

Cuando el registro de un estado debe existir aunque no se haya creado antes. Para eliminación usa identificadores inequívocos, revisión previa, autorización y una política de conservación; fuera del laboratorio no copies el borrado como receta general.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Crea ficha 51 inexistente con upsert, sala Norte mediante $setOnInsert, estado pendiente mediante $set; consulta sala. | El upsert crea la ficha identificada y permite consultar sala y estado. |
| Intermedio | Repite para 51 con sala Sur en $setOnInsert y estado confirmado en $set; compara. | Al repetir, verifica que el dato de inserción queda intacto y cambia solo el estado. |
| Difícil | Crea fichas 52/Norte/pendiente y 53/Sur/confirmado (_id/sala/estado), confirma IDs, elimina solo 52 y comprueba 53; intenta 99 sin coincidencia. | Confirma los dos IDs antes de eliminar, verifica que el otro permanece y que 99 no se borra ni borra otros. |

[Pistas progresivas](../practicas/05-pistas.md) · [Rectifica tus resultados](../practicas/05-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. upsert true permite insertar si no coincide. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Crea una ficha 502 que represente un puesto de la sala Este reservado inicialmente. Actualiza su disponibilidad sin cambiar la sala aunque intentes asignar Oeste durante la inserción. Crea otra ficha 503 a tu elección. Consulta ambas; elimina exclusivamente la 502 tras comprobarla. Demuestra que 503 permanece.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[updateOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateOne/) · [deleteOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.deleteOne/)

[← Capítulo 04](04-actualiza-documentos-con-operadores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Colección nueva, ID51 inexistente: upsert con sala Norte y estado pendiente.
- **7 días:** Repite con sala Sur en $setOnInsert y estado confirmado.
- **30 días:** Inserta 52 y 53, elimina solo 52 y consulta 53, intenta borrar 99 sin coincidencias.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 06](06-modela-colecciones-e-inspecciona-metadatos.md).
