# 07 · Recorre una lista sin romper nombres con espacios

[Anterior](06-escribe-tu-primer-guion-con-una-decision.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](08-reutiliza-una-comprobacion-con-funciones.md)

## Antes de seguir

Un **arreglo** guarda varios valores con sus límites; un **bucle** repite instrucciones para cada valor. `"${nombres[@]}"` entrega cada título completo, y `total=$((total + 1))` hace una suma al final de cada vuelta. Recorre a mano las dos primeras vueltas: anota qué texto recibiría `printf` y cuándo pasa el contador de 0 a 1.

Tienes tres títulos. Uno contiene espacios, pero sigue siendo un solo título. Vamos a recorrerlos sin cortarlos en palabras.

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
