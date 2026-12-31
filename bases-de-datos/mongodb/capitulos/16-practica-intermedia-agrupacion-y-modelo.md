# 16 · Práctica intermedia: agrupación y modelo

[← Capítulo 15](15-practica-facil-consulta-un-catalogo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 17 · Práctica avanzada: recuperación y permisos

## Antes de empezar: recupera y anticipa

Un club necesita totales por sede sin duplicar perfiles ni duplicar altas. Recupera [modelo](06-modela-colecciones-e-inspecciona-metadatos.md), [agrupación](07-agrupa-mediante-etapas.md), [lotes](09-operaciones-por-lotes.md). Objetivo: agrupar, diseñar identidades y comprobar resultado parcial.

## Las piezas antes de escribir código

- aggregate recibe una lista de etapas: $group crea un registro por clave; "$sede" referencia el campo. $sum con "$cantidad" suma cantidades; con 1 cuenta documentos. $sort con -1 orden descendente y 1 ascendente. Una coma separa etapas.
- Una referencia guarda el ID de otro documento. Un lote ordenado se detiene al primer error; no deshace por sí solo los anteriores. En papel usa datos indicados; en mongosh solo si cuentas con colección desechable preparada como en 02.

## Observa, predice y comprueba

Fichas ID/sede/cantidad: 20/Sur/4,21/Norte/3,22/Norte/1,23/Sur/0.

```javascript
db.fichas.aggregate([
  {$group:{_id:"$sede",total:{$sum:"$cantidad"},n:{$sum:1}}},
  {$sort:{total:-1,_id:1}}
])
```

Agrupa primero y suma; luego ordena por total y finalmente por sede.

Antes de abrir la clave, predice qué sede sale primero, ambos totales y conteos. Qué ocurre si el conteo excluye cero?

<details><summary>Resultado esperado y explicación</summary>

Norte: total 4 n=2; Sur: total 4 n=2. Empate se ordena por sede. Si cuentas solo cantidades positivas, Sur queda incorrectamente con n=1.

</details>

Una suma de 4 no dice si fue una sola venta o dos. Conserva ambos campos y prueba orden cuando las filas iniciales llegan Sur primero.

<details><summary>Mapa visual después de tu predicción</summary>

![Agrupar y sumar → Conservar identidad → Verificar lotes](../assets/16-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con los datos completos de cada caso; si no tienes motor, escribe consulta o traza y marca ejecución pendiente. Nunca uses datos reales, infraestructura compartida ni credenciales. Entrega razonamiento y predicción antes de consultar rectificación; compara casos de aceptación con tu evidencia.

### Fácil

Ventas ficticias ID/zona/unidades: 1/Sur/2,2/Norte/5,3/Sur/3,4/Norte/0,5/Este/5. Agrupa por zona con suma y cantidad de registros, ordena total descendente y zona ascendente. No excluyas el cero. Entrega pipeline, tabla predicha, justificación del empate.

### Intermedia

Catálogo ficticio: autores A1/Ana,A2/Luz; libros L1/A1/Atlas,L2/A1/Mapa,L3/A2/Relato. Decide si duplicar nombre en cada libro o guardar referencia. Ana cambia de nombre a Aída. Dibuja dos colecciones, enumera referencias intactas y qué documento modificar. Aceptación: ningún libro reescrito, sin confundir referencia con unión automática.

### Difícil

Un lote de inserción ordenado en colección ficticia ya contiene ID 40. Llega 41/a,40/b,42/c. Predice inserciones confirmables, error y qué comprobar antes de reintentar. Entrega plan de consulta por IDs y explica diferencia frente a lote desordenado. Aceptación: no considerar lote atómico ni sobrescribir ID40.

[Pistas progresivas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Separa entorno y alcance técnico; no es nota acumulativa.

- **24 h:** Zona A valores 0,5 y B 5: agrega suma y n.
- **7 días:** Autor B1 asociado a tres títulos; cambia nombre: cuántas fichas de autor cambian?
- **30 días:** Lote ordenado: existente 9, llega 8,9,10; decide qué reintentar tras consultar IDs.

Consulta las claves de recuperación después del intento.

**Validación documental:** referencias oficiales cotejadas; motor pendiente. [Contraprueba de diseño](../practicas/16-rectifica-tu-solucion.md#contraprueba-de-diseño).

[group](https://www.mongodb.com/docs/manual/reference/operator/aggregation/group/) · [sort](https://www.mongodb.com/docs/manual/reference/operator/aggregation/sort/) · [bulkWrite](https://www.mongodb.com/docs/manual/reference/method/db.collection.bulkWrite/)

[← Capítulo 15](15-practica-facil-consulta-un-catalogo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 17 · Práctica avanzada: recuperación y permisos
