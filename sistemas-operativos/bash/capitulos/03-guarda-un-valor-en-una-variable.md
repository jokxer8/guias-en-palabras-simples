# 03 · Guarda un valor y úsalo con comillas

[← Capítulo 02](02-argumentos-y-comillas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 04](04-conecta-comandos-con-tuberias.md)

Si escribes el nombre de un informe cinco veces, corregirlo luego da más trabajo. Puedes darle un nombre una sola vez: `titulo='Informe de práctica'` asigna una frase a la variable `titulo`, sin espacios a los lados del igual.

En el capítulo 02 usaste comillas para mantener una frase como un solo argumento. Aquí sirven además para decidir qué se imprime: con `"$titulo"`, Bash usa el valor completo; con `'$titulo'`, imprime los caracteres `$titulo` tal como están escritos.

**Meta:** Reutiliza una frase sin separar sus palabras.  
**Antes de empezar:** Usa Bash en tu entorno de práctica. No hacen falta archivos ni privilegios.

## 1. Guarda y recupera un texto

- **¿Por qué?** Cambiar un único valor es más fácil que perseguir varias copias de la misma frase.
- **¿Para qué?** Cambiar un dato en un solo lugar y conservar los espacios de una frase.
- **¿Cómo?** Escribe `nombre='valor'` sin espacios alrededor del igual. Para leerlo como un solo argumento, usa `"$nombre"`.
- **¿Cuándo usarlo?** Cuando el mismo valor aparece varias veces o puede cambiar.

```mermaid
flowchart LR
    A["Asigna el texto"] --> B["Léelo con comillas dobles"] --> C["Conserva los espacios"]
```

**El recorrido en texto:** Asigna el texto → Léelo con comillas dobles → Conserva los espacios.

## Práctica

Predice las dos líneas y ejecuta el ejemplo.

```bash
titulo='Informe de práctica'
printf 'Título: %s\n' "$titulo"
printf 'Literal: %s\n' '$titulo'
```

Comprueba que la primera línea imprime `Título: Informe de práctica` y la segunda `Literal: $titulo`. Ahora escribe un ejemplo propio que use la misma variable en un encabezado y en un pie. Cambia el título una sola vez y comprueba que se actualicen las dos líneas, sin volver a escribir la frase.

## Un paso más

Usa `"${titulo}_copia"` si quieres añadir texto pegado al nombre. Las llaves aclaran dónde termina el nombre de la variable.

**Fuente de consulta:** [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).
