# 06 · Modela colecciones e inspecciona metadatos

[← Capítulo 05](05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Usa mongosh conectado a un motor desechable autorizado. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Sin consultar el capítulo anterior: Qué distingue colecciones y fichas? Cómo se consulta por campo? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Documento incrustado vive dentro de otro; referencia conserva ID de otra ficha pero no garantiza integridad automática; getCollectionInfos devuelve metadatos, no contenido.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una biblioteca necesita mostrar el título de cada libro junto a su ubicación, pero también consulta los datos de sus autores, que pueden participar en varios libros. No todo debe guardarse de la misma manera.

## ¿Por qué?

Elegir la forma del documento según cómo se consultará evita repetir datos que cambian y facilita las lecturas de información relacionada.

## ¿Para qué?

Distinguir un documento incrustado de una referencia mediante identificador y revisar el catálogo de colecciones.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Datos juntos, referencias para datos compartidos e inspección de colecciones.](../assets/06-recorrido.svg)

</details>

### Entiende las piezas antes de modelar

- Un documento incrustado es otro conjunto de campos guardado dentro del documento principal: `ubicacion: { sala: "Norte", nivel: 2 }`. Las llaves internas representan una unidad relacionada; no otra colección.
- Una referencia es un valor que identifica un documento almacenado aparte, por ejemplo `autor_id: 601`. MongoDB no impone automáticamente una clave foránea porque el campo se llame autor_id. Si cambias o eliminas el autor, debes controlar que las referencias sigan válidas.
- La notación de punto dentro de una cadena, `"ubicacion.sala"`, indica un camino hacia un campo interno. Aquí las comillas dobles son necesarias para expresar el nombre completo del camino. El operador de igualdad implícito de un filtro funciona igual que antes.
- `db.getCollectionInfos(filtro, opciones)` devuelve una lista con metadatos: datos que describen las colecciones en vez del contenido de sus documentos. `name` es el nombre, `type` distingue una colección de otros tipos como vistas; `nameOnly: true` limita esos resultados a nombre y tipo. La coma separa filtro y opciones.

### Paso 1: prepara un modelo pequeño

Verifica que estás en el motor desechable autorizado:

```javascript
use biblioteca_modelo_lab
db.getName()
show collections
```

Si autores_lab o libros_modelo_lab existen, elige nombres nuevos y ajusta cada referencia. No borres colecciones. Inserta un autor que dos libros puedan compartir; cada libro tendrá su ubicación propia.

```javascript
db.autores_lab.insertOne({ _id: 601, nombre: "Ada Sol" })
db.libros_modelo_lab.insertMany([
  { _id: 611, titulo: "Viento", autor_id: 601, ubicacion: { sala: "Norte", nivel: 2 } },
  { _id: 612, titulo: "Río", autor_id: 601, ubicacion: { sala: "Sur", nivel: 1 } }
])
```

### Paso 2: lee datos relacionados

¿Encontrarás ambos libros al pedir la sala Norte? Predice la ficha y ejecuta:

```javascript
db.libros_modelo_lab.find({ "ubicacion.sala": "Norte" })
db.autores_lab.find({ _id: 601 })
```

Se espera el libro Viento y, en la segunda consulta, Ada Sol. No se ha hecho una combinación automática: recuperamos la ubicación junto al libro y consultamos al autor por separado. Si las ubicaciones cambian independientemente por libro, ese modelo resulta natural; compartir los datos del autor evita copiar su nombre en todas las fichas. La agrupación y las combinaciones se estudian después.

### Paso 3: distingue contenido y descripción

```javascript
db.getCollectionInfos({ name: "libros_modelo_lab" }, { nameOnly: true })
```

Espera un elemento con nombre libros_modelo_lab y tipo collection; no verás los títulos de los libros. Esta lectura puede necesitar permisos específicos de listado de colecciones. Si el motor responde que no estás autorizado, detente; no aumentes tus permisos ni cambies usuarios.

Evita documentos que crecen sin límite: por ejemplo, cientos de miles de préstamos en una lista dentro de una ficha. Evalúa la cantidad de elementos y cómo cambian. MongoDB limita el tamaño de un documento BSON a 16 MiB.

## ¿Cuándo usarlo?

Incrusta información pequeña que pertenece a un solo documento y suele leerse con él. Considera referencias cuando una entidad se comparte, cambia independientemente o crece mucho. No hay una regla única: escribe primero cuáles son tus consultas habituales.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Modela libro L1, título Mapa, sala Norte y autor por ID A1; documento de autor A1 nombre Ada. | El documento representa sala y referencia de autor con el ID ficticio solicitado. |
| Intermedio | Añade libro L2, título Atlas, sala Sur, mismo autor A1: consulta por sala y comprueba fichas. | La consulta por sala corresponde a los libros registrados, no a la lista de autores. |
| Difícil | Añade L3, título Guía, sala Norte, referencia a autor A99 inexistente; detecta inconsistencia mediante consulta manual y explica por qué metadatos no certifican relación. | Detecta referencia inexistente manualmente y distingue datos de colección y metadatos sin borrar. |

[Pistas progresivas](../practicas/06-pistas.md) · [Rectifica tus resultados](../practicas/06-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Documento incrustado vive dentro de otro. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Diseña una ficha 613 de un nuevo libro ficticio del autor 601 en la sala Norte. Incluye un nivel y título propios. Recupera solo los de Norte y compara el número de fichas antes y después. Obtén los metadatos de autores_lab y explica por qué no devuelven el nombre Ada Sol.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[Modelado](https://www.mongodb.com/docs/manual/data-modeling/best-practices/) · [getCollectionInfos](https://www.mongodb.com/docs/manual/reference/method/db.getCollectionInfos/) · [Límites](https://www.mongodb.com/docs/manual/reference/limits/)

[← Capítulo 05](05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Autor A1 y libro L1 sala Norte referencia A1: representa documentos.
- **7 días:** Añade L2 sala Sur mismo A1, consulta libros por Sur.
- **30 días:** L3 autor A99 no registrado; identifica referencia inconsistente sin alterar catálogo. Metadatos no prueban relación.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 07](07-agrupa-mediante-etapas.md).
