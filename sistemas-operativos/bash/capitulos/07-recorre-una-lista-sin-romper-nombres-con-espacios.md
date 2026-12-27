# 07 · Recorre una lista sin romper nombres con espacios

[Anterior](06-escribe-tu-primer-guion-con-una-decision.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](08-reutiliza-una-comprobacion-con-funciones.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **arreglo, condición y contador** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`for ... in ...; do ...; done` repite; `"${nombres[@]}"` mantiene elementos separados; `$((...))` calcula.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Tienes tres títulos. Uno contiene espacios, pero sigue siendo un solo título. Vamos a recorrerlos sin cortarlos en palabras.

Un **arreglo** guarda varios valores con sus límites; un **bucle** repite instrucciones para cada valor. `"${nombres[@]}"` entrega cada título completo, y `total=$((total + 1))` hace una suma al final de cada vuelta. Recorre a mano las dos primeras vueltas: anota qué texto recibiría `printf` y cuándo pasa el contador de 0 a 1.

## ¿Por qué?
Si Bash pierde los límites entre elementos, tu guion puede informar o procesar nombres que nunca existieron.

## ¿Para qué?
Un **arreglo** conserva varios valores por separado. Un **bucle** repite el mismo paso para cada valor.

## ¿Cómo?

```text
[nota inicial.txt] [plan.txt] [cierre final.txt]
        ↓              ↓              ↓
     vuelta 1       vuelta 2       vuelta 3
```

Escribe el ejemplo en una terminal Bash después de seguir a mano las primeras dos vueltas. Usa solo textos ficticios; no abre ni modifica archivos.

```bash
nombres=('nota inicial.txt' 'plan.txt' 'cierre final.txt')
total=0
for nombre in "${nombres[@]}"; do
    printf 'Revisar: <%s>\n' "$nombre"
    total=$((total + 1))
done
printf 'Total: %s\n' "$total"
```

Cada título va entre comillas en la lista. `"${nombres[@]}"` entrega cada elemento por separado, preservando sus espacios. `"$nombre"` mantiene ese límite cuando lo pasas a `printf`.

## ¿Cuándo usarlo?
Cuando manejas una colección de valores ya definidos en Bash. No pegues la salida de `ls` como lista de archivos: deberías conservar los límites originales de los nombres.

## Comprueba el resultado
Deben salir tres líneas `Revisar:` y después `Total: 3`. El primer elemento aparece completo entre `< >`. Repite con `nombres=()`: el total debe ser cero, sin líneas `Revisar:`.

## Un paso más
Un elemento vacío y una lista vacía no son lo mismo. Con `nombres=('')` aparece `Revisar: <>` y el total es uno. Decide si un nombre vacío tiene sentido antes de enviarlo a un comando.

**Fuente:** [Manual de Bash: arreglos](https://www.gnu.org/software/bash/manual/html_node/Arrays.html).

**Verificación editorial:** Práctica reproducida con Bash y datos ficticios.

### Mapa de la idea · Recorrido seguro

Lee el recorrido sin asumir un resultado: Colección de nombres → Elemento completo → Acción por elemento → Comparación de cantidad.

~~~mermaid
flowchart LR
 A["Colección de nombres"] --> B["Elemento completo"] --> C["Acción por elemento"] --> D["Comparación de cantidad"]
~~~

## Comprueba tu autonomía

**Datos para las actividades:** Lista inicial: «Sala Norte», «Sala Sur», «Sala Este»; añade «Sala  Oeste» (dos espacios). Lista nueva: «Puesto A», «Puesto B», «Puesto C», «Puesto D».

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice contador tras dos vueltas de una lista de tres. | Tabla de dos vueltas con nombre completo y valor del contador en cada paso. |
| Intermedia · transfiere | Agrega un nombre con dos espacios y confirma número de elementos y líneas. | Lista extendida con nombre que contiene espacios dobles; registra elementos e impresiones totales. |
| Difícil · decide | Construye una lista de cuatro etiquetas ficticias; imprime una por vuelta y total al final. | Cuatro etiquetas ficticias impresas en su orden y contador final coherente; no divide nombres por espacios. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-07) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-07).

**Recuperación activa:**

- **24 horas:** Traza una lista «Oficina 1», «Oficina 2»; indica contador si se agrega «Sala  A» y número de líneas incluyendo total.
- **7 días:** Recorre el arreglo `nombres=('Sector A' '' 'Sector  B')` con un contador, delimitando cada etiqueta entre < y >. Predice las tres vueltas y los saltos de línea. Después ejecuta con `nombres=()`; explica por qué la cadena vacía y la ausencia de elementos producen totales distintos.
- **30 días:** Un cartel duplicó los nombres porque recorría `for nombre in ${nombres[@]}; do ...; done` sin delimitar la expansión. Usa exactamente «Oficina Norte» y «Sala  B», en una carpeta sin otros datos, y compara vueltas y total con y sin comillas. Repara la expansión y demuestra que ninguna etiqueta se corta; conserva el texto de cada nombre.

[Contrasta estos dos repasos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#capítulo-07). Los plazos son orientativos y comienzan al estudiar esta lección. La recuperación del módulo tiene su propio calendario a partir del cierre de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](08-reutiliza-una-comprobacion-con-funciones.md).
