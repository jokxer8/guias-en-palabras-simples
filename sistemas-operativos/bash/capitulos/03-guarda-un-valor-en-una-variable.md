# 03 · Guarda un valor y úsalo con comillas

[← Capítulo 02](02-argumentos-y-comillas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 04](04-conecta-comandos-con-tuberias.md)

## Antes de seguir

En el capítulo 02 usaste comillas para que un argumento con espacios no se dividiera. Hoy cambiarás el texto en un solo lugar. `titulo='Informe de práctica'` da al valor el nombre `titulo`; `$titulo` pide recuperarlo. Con comillas dobles, Bash lo lee y conserva sus espacios; con comillas simples, conserva el signo ` como texto. Antes de probar, explica cuál de los dos formatos mostraría el nombre en vez de su valor.

Si escribes el nombre de un informe cinco veces, corregirlo luego da más trabajo.

**Meta:** Reutiliza una frase sin separar sus palabras.  
**Antes de empezar:** Usa Bash en tu entorno de práctica. No hacen falta archivos ni privilegios.

## 1. Guarda y recupera un texto

- **¿Por qué?** Una variable es un nombre que guarda un valor para usarlo después.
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

Comprueba que la primera línea imprime `Título: Informe de práctica` y la segunda `Literal: $titulo`. Cambia solo el valor y comprueba que únicamente cambia la primera salida.

## Un paso más

Usa `"${titulo}_copia"` si quieres añadir texto pegado al nombre. Las llaves aclaran dónde termina el nombre de la variable.

**Fuente de consulta:** [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).
