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

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice contador tras dos vueltas de una lista de tres. | Tabla de dos vueltas con nombre completo y valor del contador en cada paso. |
| Intermedia · transfiere | Agrega un nombre con dos espacios y confirma número de elementos y líneas. | Lista extendida con nombre que contiene espacios dobles; registra elementos e impresiones totales. |
| Difícil · decide | Construye una lista de cuatro etiquetas ficticias; imprime una por vuelta y total al final. | Cuatro etiquetas ficticias impresas en su orden y contador final coherente; no divide nombres por espacios. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-07) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-07).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre arreglo, condición y contador sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.
