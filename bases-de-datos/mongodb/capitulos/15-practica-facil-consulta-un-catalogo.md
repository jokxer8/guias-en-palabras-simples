# 15 · Práctica fácil: consulta un catálogo

[← Capítulo 14](14-copia-restauracion-y-actualizacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-practica-intermedia-agrupacion-y-modelo.md)

## Antes de empezar: recupera y anticipa

En una biblioteca pequeña localiza libros y corrige una ficha sin cambiar las demás. Recupera [find y filtros](03-filtra-documentos-y-proyecta-campos.md), [actualización](04-actualiza-documentos-con-operadores.md) y [referencias](06-modela-colecciones-e-inspecciona-metadatos.md). Objetivo: distinguir selección, presentación y modificación puntual.

## Las piezas antes de escribir código

- En cada fila de papel ID corresponde a _id; nombre y stock son campos. Un filtro selecciona documentos y la proyección elige campos; 1 los incluye. $gte significa mayor o igual; $set cambia solo lo que se nombra. Las llaves agrupan campos, los dos puntos separan campo y valor, las comas separan pares. Recupera la inserción de [02](02-inserta-y-consulta-documentos.md) si necesitas cargar una colección desechable, con los datos de la tabla.
- find se escribe en mongosh; updateOne cambia a lo sumo un documento. matchedCount dice cuántos coincidieron. Evita upsert en el reto; un ID inexistente no debe crear fila.

## Observa, predice y comprueba

Catálogo ficticio ID/título/copias: 1/Sol/1, 2/Luna/2, 3/Mar/5. Los documentos tendrían campos _id, titulo y copias. La consulta no cambia los datos.

```javascript
db.catalogo.find({copias:{$gte:2}},{_id:1,titulo:1})
```

El primer argumento aplica el filtro, el segundo presenta campos. En papel, tacha primero las filas que no cumplen y copia luego solo dos campos.

Predice IDs con 1,2,5 y el resultado si cambias el filtro a igualdad exacta antes de abrir la solución.

<details><summary>Resultado esperado y explicación</summary>

Se muestran IDs 2,3/títulos Luna,Mar (sin garantía de orden); con igualdad solo 2. No se modifican copias.

</details>

Si usas un filtro >2, se pierde la igualdad. Restáuralo a >=2 y verifica también el valor interior 5; si proyectas copias por error, no cumples el entregable.

<details><summary>Mapa visual después de tu predicción</summary>

![Elegir documentos → Elegir campos → Modificar por ID](../assets/15-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con los datos completos de cada caso; si no tienes motor, escribe consulta o traza y marca ejecución pendiente. Nunca uses datos reales, infraestructura compartida ni credenciales. Entrega razonamiento y predicción antes de consultar rectificación; compara casos de aceptación con tu evidencia.

### Fácil

En un kiosco de plantas ficticio, documentos ID/nombre/stock: 7/Menta/0, 8/Romero/3, 9/Albahaca/6, 10/Tomillo/2. Escribe un find que devuelva solo ID y nombre con stock >=3. Entrega filtro y predicción; prueba 2,3,6 y comprueba que el cero no es ausente.

### Intermedia

En préstamos ficticios ID/estado/cantidad: 20/pendiente/0, 21/prestado/3, 22/pendiente/3. Necesitas cambiar solamente el 22 a devuelto (mantén cantidad). Escribe actualización puntual, predice todas las filas, verifica que 20 y 21 permanecen. Caso negativo ID 99 inexistente: no crear documento.

### Difícil

En cursos ficticios ID/título/aula: 31/Redes/A, 32/Datos/A, 33/Arte/B. Cambia aula únicamente de 32 a C con updateOne y luego consulta los IDs de aula A. Entrega ambas operaciones, traza y explica por qué no borrar la fila antigua y crear otra. Aceptación: ID 32 sigue existiendo; aula A conserva solo su otro integrante.

[Pistas progresivas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Separa entorno y alcance técnico; no es nota acumulativa.

- **24 h:** Stock 0,2,4 con IDs 1,2,3: filtra >=2 y nombra IDs.
- **7 días:** IDs 5/activo y 6/activo: cambia solo 6 a archivado y predice ambos.
- **30 días:** ID inexistente 12 al cambiar estado: explica diferencia de consulta sin coincidencia y alta.

Consulta las claves de recuperación después del intento.

**Validación documental:** referencias oficiales cotejadas; motor pendiente. [Contraprueba de diseño](../practicas/15-rectifica-tu-solucion.md#contraprueba-de-diseño).

[find](https://www.mongodb.com/docs/manual/reference/method/db.collection.find/) · [updateOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateOne/)

[← Capítulo 14](14-copia-restauracion-y-actualizacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-practica-intermedia-agrupacion-y-modelo.md)
