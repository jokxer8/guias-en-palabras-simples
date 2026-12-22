# PostgreSQL desde cero

![En palabras simples · PostgreSQL desde cero](assets/portada-en-palabras-simples.svg)

[← Bases de datos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** En desarrollo · 12 capítulos publicados.

Usa PostgreSQL desde psql.

## Antes de empezar

El cliente psql y una base de práctica a la que ya tengas acceso. El primer capítulo no modifica datos.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-ubicate-en-una-sesion-de-psql.md).

**Último capítulo:** [12 · Distingue disponibilidad, respaldo y acceso remoto](capitulos/12-distingue-disponibilidad-respaldo-y-acceso-remoto.md).

## Tu ruta de aprendizaje

![Comprueba base y rol → Resume por estación → Restaura y compara el catálogo](assets/mapa-del-recorrido.svg)

1. Comprueba base y rol.
2. Resume por estación.
3. Restaura y compara el catálogo.

**Meta del recorrido:** Preparar un catálogo de estaciones, generar un informe reproducible y recuperar una copia aislada.

## Una prueba para aterrizarlo

Puedes tener una tabla `estaciones` en dos bases. Antes de contar bicicletas, confirma la base activa y el rol de la sesión. Si el contexto no coincide, detente aunque el nombre de la tabla sea correcto.

**Evidencia que puedes guardar al terminar:** Un reporte de estaciones que se puede reconstruir, con controles de rol y una comparación después de recuperar una copia.

## Qué comprobarás en el primer capítulo

**Resultado esperado:** La primera línea describe la conexión. La segunda muestra, por ejemplo, bicicletas_lab y un rol de práctica. No esperes esos nombres si en tu instalación los elegiste distintos.

**Práctica:** Anota la base y el rol efectivo. Si tienes acceso a otra base de laboratorio del mismo servidor, abre otra sesión y repite la consulta.

[Pistas](practicas/01-pistas.md) · [Rectifica tu solución](practicas/01-rectifica-tu-solucion.md)

## Qué viene después

**13 · Práctica fácil: consulta una estación** (pendiente). El Plan Maestro pone los temas en orden y reserva las prácticas fácil, intermedia y avanzada para el final.

[Libro de referencia y secuencia](PLAN-MAESTRO.md) · [Referencia oficial del primer capítulo](https://www.postgresql.org/docs/18/app-psql.html)
