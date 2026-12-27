# Pistas por reto · C# 13

[Volver al capítulo](../capitulos/13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md) · [Rectificación](./13-rectifica-tu-solucion.md)

Abre una pista cada vez. Intenta el ejercicio de nuevo antes de abrir la siguiente.

## Fácil

<details><summary>Pista 1</summary>

Una tarea queda identificada por su ID aunque el título coincida.

</details>

<details><summary>Pista 2</summary>

Qué cambia al buscar 2 y qué pasa al buscar 9?

</details>

<details><summary>Pista 3</summary>

Prepara dos entradas y una tabla con ambos estados antes/después.

</details>

<details><summary>Pista 4</summary>

Busca solo t.Id == solicitado; valida existencia antes de guardar copia.

</details>

## Intermedio

<details><summary>Pista 1</summary>

Releer candidato verifica lo que se guardó, no solo lo que quedó en memoria.

</details>

<details><summary>Pista 2</summary>

Qué estados deben conservar 22 y 24?

</details>

<details><summary>Pista 3</summary>

Prepara tres registros, compara fuente contra vuelta después de completar 23.

</details>

<details><summary>Pista 4</summary>

Usa el modelo de lectura validada y CreateNew con un nombre candidato distinto.

</details>

## Difícil

<details><summary>Pista 1</summary>

FileMode.CreateNew exige que el archivo no exista.

</details>

<details><summary>Pista 2</summary>

Qué casos permiten crear candidato y cuáles deben dejarlo intacto?

</details>

<details><summary>Pista 3</summary>

Crea carpetas por separado para duplicado, roto, candidato previo y caso válido; guarda sus textos antes.

</details>

<details><summary>Pista 4</summary>

Verifica fuente antes/después; intenta escribir únicamente tras datos válidos e ID encontrado; captura IOException para candidato previo.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al enunciado](../capitulos/13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md)

1. Dibuja el estado de entrada y la salida en dos columnas.
2. Separa deserialización, reglas y persistencia. Si hay coincidencia por título pero no por ID, la operación debe devolver ausente.
3. Prueba primero el caso esperado y luego uno que deba rechazarse. Un rechazo correcto no cambia la entrada.

</details>
