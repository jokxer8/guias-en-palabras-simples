# 07 · Agrupa mediante etapas

[← Capítulo 06](06-modela-colecciones-e-inspecciona-metadatos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Usa mongosh conectado a un motor desechable autorizado. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Sin consultar el capítulo anterior: Cómo filtras documentos? Qué datos requiere sumar? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** pipeline es lista de etapas; $match filtra, $group reúne por _id, $sum agrega valores o cuenta usando 1; $sort ordena, 1 ascendente.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

La cafetería registra pedidos, incluidos cancelados. Queremos saber cuánto ingresó por bebida y cuántos pedidos pagados hubo.

## ¿Por qué?

Filtrar no basta para sumar varios documentos. Dividir una consulta en etapas permite comprobar qué sale de cada transformación.

## ¿Para qué?

Crear una agregación de lectura, distinguir selección de agrupación y ordenar los resultados sin cambiar pedidos.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Filtra pedidos pagados, agrupa por bebida y ordena los totales.](../assets/07-recorrido.svg)

</details>

### Las piezas antes del ejemplo

- Una tubería de agregación es una lista ordenada de etapas. El método `aggregate([...])` recibe esa lista entre corchetes; una coma separa etapas escritas entre llaves.
- `$match` decide qué documentos pasan, con filtros como los del capítulo 03. El signo dólar identifica un operador.
- `$group` reúne documentos por una clave. Dentro de esa etapa `_id: "$bebida"` indica que el valor del campo bebida será la clave del grupo y no el identificador original. Las comillas encierran la expresión de camino; el dólar al principio señala el campo.
- `total: { $sum: "$importe" }` crea el campo total de salida y suma importes numéricos. `pedidos: { $sum: 1 }` suma uno por documento, para contarlos.
- `$sort: { total: -1, _id: 1 }` ordena del mayor al menor por total; desempata por nombre ascendente. El signo menos indica dirección, no una resta.
- Estas etapas no escriben datos. Otras, como `$out` y `$merge`, pueden escribir y quedan fuera del ejercicio.

### Paso 1: prepara datos ficticios

En mongosh y una instancia local autorizada, selecciona una base desechable. Verifica que pedidos_resumen_lab no exista; si existe, elige otro nombre y cambia todas las referencias. No borres nada.

```javascript
use cafeteria_resumen_lab
db.getName()
show collections
```

```javascript
db.pedidos_resumen_lab.insertMany([
  { _id: 701, bebida: "Café", importe: 50, estado: "pagado" },
  { _id: 702, bebida: "Té", importe: 30, estado: "pagado" },
  { _id: 703, bebida: "Café", importe: 60, estado: "pagado" },
  { _id: 704, bebida: "Té", importe: 30, estado: "cancelado" }
])
```

### Paso 2: comprueba cada transformación

Predice cuántos pedidos pagados pasan. Ejecuta primero el filtro:

```javascript
db.pedidos_resumen_lab.aggregate([
  { $match: { estado: "pagado" } }
])
```

Se esperan tres documentos. Luego agrupa y ordena:

```javascript
db.pedidos_resumen_lab.aggregate([
  { $match: { estado: "pagado" } },
  { $group: { _id: "$bebida", total: { $sum: "$importe" }, pedidos: { $sum: 1 } } },
  { $sort: { total: -1, _id: 1 } }
])
```

| _id | total | pedidos |
|---|---:|---:|
| Café | 110 | 2 |
| Té | 30 | 1 |

Si omites el dólar dentro de "$bebida", agrupas por texto constante y no por el campo. Después de agrupar ya no existen los campos originales no conservados.

## ¿Cuándo usarlo?

Para indicadores y totales por categoría. Si solo quieres documentos individuales, find puede bastar. Comprueba números pequeños antes de calcular sobre muchos datos.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Agrupa dos ventas ficticias (_id 1, sala Norte, monto2, estado pagado) y (_id 2, sala Norte, monto3, estado pagado). | Agrupa las dos ventas y calcula total por sala. |
| Intermedio | Registros _id/sala/monto/estado: 1/Norte/4/pagado,2/Sur/2/pagado,3/Norte/1/pagado,4/Sur/8/pendiente; filtra pagos, suma y cuenta por sala. | El informe incluye únicamente pagos, con suma y número de registros por sala. |
| Difícil | Agrega pago 5/Sur/3/pagado al caso intermedio (Sur empata con Norte), compara orden con criterio de desempate por sala y confirma que no cambió colección. | El desempate vuelve estable el orden para totales iguales; comprueba que agregar no altera colección. |

[Pistas progresivas](../practicas/07-pistas.md) · [Rectifica tus resultados](../practicas/07-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. pipeline es lista de etapas. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

En otra colección nueva, simula cuatro préstamos: sala Norte, 2 y 3 libros devueltos; sala Sur, 4 libros devueltos y 7 pendientes. Obtén total de libros devueltos y cantidad de registros por sala, ordenados de menor a mayor por total. Predice ambos resultados.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[Aggregation pipeline](https://www.mongodb.com/docs/manual/core/aggregation-pipeline/) · [$group](https://www.mongodb.com/docs/manual/reference/operator/aggregation/group/)

[← Capítulo 06](06-modela-colecciones-e-inspecciona-metadatos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Ventas Norte 2,3: suma y cuenta.
- **7 días:** Sur 5 pagado, Norte 1 pagado, Norte 4 pagado y Sur 9 pendiente: filtra antes de agrupar.
- **30 días:** Ambas salas total 5: agrega criterio sala ascendente para desempatar y compara documentos completos.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 08](08-indices-y-planes-de-consulta.md).
