# 03 · Filtra documentos y proyecta campos

[← Capítulo 02](02-inserta-y-consulta-documentos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Usa mongosh conectado a un motor desechable autorizado. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Sin consultar el capítulo anterior: Qué es filtro? Cómo se escribe un valor numérico no textual? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** find acepta documento de filtro y proyección; $gte y $lt comparan números; 1 incluye y 0 excluye; _id es excepción a mezcla de inclusión y exclusión.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Imagina que el catálogo del capítulo anterior crece a cientos de libros. Para buscar los que se pueden prestar necesitas elegir cuáles coinciden y, además, mostrar solo los campos que interesan. No tienes que borrar ni cambiar ninguna ficha para obtener una lista breve.

## ¿Por qué?

Una búsqueda restringe documentos; una proyección limita los datos que aparecen de cada documento. Confundirlas puede hacer que una consulta no encuentre lo que buscabas.

## ¿Para qué?

Combinar criterios y devolver una selección de campos, sin alterar el catálogo.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![El filtro elige documentos y la proyección elige campos; el catálogo permanece intacto.](../assets/03-recorrido.svg)

</details>

### Primero entiende las piezas

- En mongosh, `find(filtro, proyeccion)` admite dos documentos entre los paréntesis, separados por una coma. El primero dice qué fichas deben coincidir. El segundo dice qué campos se muestran. Si omites el segundo, se devuelven todos los campos.
- Recuerda las llaves para un documento, los dos puntos entre campo y valor, las comas entre pares y las comillas dobles para texto. En un filtro con varios campos separados por coma se deben cumplir todos.
- `$` al principio de un nombre como `$gte` distingue un operador especial de MongoDB. `$gte` significa mayor o igual que; `$lt` significa menor que. Se escriben dentro de otro documento, como valor del campo que queremos comparar. Dos criterios para un mismo campo se ponen juntos dentro de esas llaves.
- En la proyección, `1` pide incluir un campo y `0` pide excluirlo; no son los valores de los campos. MongoDB incluye `_id` por defecto: podemos excluirlo con 0 aunque usemos inclusión en los demás campos. No mezcles inclusión y exclusión de otros campos en la misma proyección.
- `use`, `db.getName()` y `show collections` confirman base y colecciones. `insertMany` recibe una lista delimitada por corchetes; cada ficha tiene un identificador único. Los puntos enlazan la base, la colección y su método.

### Paso 1: prepara tres fichas distintas

En tu mongosh de laboratorio, revisa el contexto:

```javascript
use biblioteca_lab
db.getName()
show collections
```

Si existe la colección ranking_lab, toma otra colección nueva de práctica y usa su nombre en todas las instrucciones siguientes. No borres ni reutilices datos reales.

```javascript
db.ranking_lab.insertMany([
  { _id: 301, titulo: "Rutas de papel", paginas: 80, disponible: true },
  { _id: 302, titulo: "Isla de tinta", paginas: 120, disponible: true },
  { _id: 303, titulo: "Puente de madera", paginas: 150, disponible: false }
])
```

Predice: cuál tiene al menos 100 páginas y está disponible? Contrasta ambos criterios por separado.

### Paso 2: filtra y reduce los campos visibles

```javascript
db.ranking_lab.find(
  { paginas: { $gte: 100 }, disponible: true },
  { _id: 0, titulo: 1, paginas: 1 }
)
```

<details>
<summary>Comprueba después de predecir</summary>

Se espera una ficha con titulo Isla de tinta y paginas 120. La ausencia del identificador y de disponible en esta vista no significa que fueron eliminados.

</details>

### Paso 3: cambia el criterio sin cambiar los documentos

```javascript
db.ranking_lab.find({ paginas: { $lt: 100 } }, { titulo: 1 })
db.ranking_lab.find({})
```

<details>
<summary>Comprueba después de predecir</summary>

La primera búsqueda debe mostrar Rutas de papel con su identificador 301. La segunda debe mostrar las tres fichas completas, sin importar el orden. Si una proyección mezcla 0 y 1 para campos ordinarios recibirás un error; el identificador es la excepción. Si escribes "100" como texto en vez de 100 como número no estás haciendo la misma comparación.

</details>

## ¿Cuándo usarlo?

Para construir una lista de catálogo, una búsqueda o un informe que solo necesite algunos campos; no para eliminar información.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Tres fichas id/titulo/paginas: 1/Mapa/80,2/Guía/100,3/Atlas/150; muestra solo títulos de >=100. | La consulta solo selecciona el límite indicado y presenta los campos solicitados. |
| Intermedio | Tres fichas id/titulo/paginas/disponible: 1/Mapa/50/true,2/Guía/100/true,3/Atlas/130/false; filtra rango 50–130 sin incluir 130 y proyecta título. | Combina rango con disponibilidad y excluye identificador en la proyección donde corresponda. |
| Difícil | Usa las tres fichas intermedias más 4/Revista/130/true. Conserva títulos de fichas disponibles con páginas desde 50 inclusive hasta 130 exclusivo; muestra campos sin _id, consulta completa después y prueba páginas >=200. | Presenta la selección, caso sin coincidencia y consulta íntegra para demostrar que conserva los cuatro documentos. |

[Pistas progresivas](../practicas/03-pistas.md) · [Rectifica tus resultados](../practicas/03-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. find acepta documento de filtro y proyección. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Con ranking_lab sin modificar, selecciona fichas con menos de 150 páginas y al menos 80. Muestra únicamente titulo y paginas, sin identificador. Predice qué dos fichas salen y, después, demuestra que el catálogo todavía tiene las tres.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** referencias oficiales cotejadas; ejecución en MongoDB de laboratorio pendiente. Los resultados son esperados.

[find](https://www.mongodb.com/docs/manual/reference/method/db.collection.find/) · [Operadores de consulta](https://www.mongodb.com/docs/manual/reference/operator/query/)

[← Capítulo 02](02-inserta-y-consulta-documentos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Fichas A 80 páginas, B 100, C 130: selecciona >=100 mostrando título.
- **7 días:** A disponible true,B true,C false: rango 80–130 sin incluir 130, título sin _id.
- **30 días:** Añade D 150 true; compara un filtro sin resultado >=200 y confirma cuatro originales completos.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 04](04-actualiza-documentos-con-operadores.md).
