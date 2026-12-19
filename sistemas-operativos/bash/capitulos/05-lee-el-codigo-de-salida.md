# 05 · Lee el resultado de un comando con su código de salida

[Anterior](04-conecta-comandos-con-tuberias.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](06-escribe-tu-primer-guion-con-una-decision.md)

Dos órdenes no muestran nada. Una encontró el texto esperado y la otra no. ¿Cómo distinguirlas?

El capítulo 04 usaba `grep` para mostrar líneas. Aquí `-F` busca texto literal y `-q` calla la salida visible; `<<<` entrega la frase de la derecha al programa. Bash deja en `$?` el estado de la última orden, así que debes guardarlo antes de ejecutar otra. Predice si los dos `grep` pueden verse iguales en la terminal y aun así dejar estados distintos.

## ¿Por qué?

El silencio no indica por sí solo éxito ni fallo.

## ¿Para qué?

El código de salida es un número que deja el comando; en Bash, `0` suele indicar éxito y un valor distinto requiere interpretar la herramienta.

## ¿Cómo?

```text
Mismo texto visible: nada. Código 0: coincidencia. Código 1: sin coincidencia.
```

En una sesión Bash interactiva, ejecuta estas líneas. No crean ni modifican archivos.

```bash
grep -Fq 'verde' <<< 'verde y azul'
resultado=$?
printf 'Coincidencia: %s\n' "$resultado"

grep -Fq 'rojo' <<< 'verde y azul'
resultado=$?
printf 'Sin coincidencia: %s\n' "$resultado"
```

Guarda `$?` justo después de cada búsqueda: ejecutar otra orden antes de leerlo puede sustituirlo por el estado de esa otra orden.

## ¿Cuándo usarlo?

Cuando un guion necesita decidir según el resultado, no según lo que se imprimió.

## Comprueba el resultado

Obtienes `Coincidencia: 0` y `Sin coincidencia: 1`. En este ejemplo, `1` no significa que la herramienta se rompió. Elige una frase y dos palabras propias: una presente y otra ausente. Mantén las mismas opciones y anota qué código usarías para que un guion decida si encontró la palabra.

## Un paso más

Para GNU grep, `2` indica un error. En una tubería Bash suele devolver el estado del último comando; no lo interpretes como el resultado individual de cada tramo.

**Referencia:** [documentación oficial](https://www.gnu.org/software/bash/manual/html_node/Exit-Status.html).

**Verificación editorial:** práctica reproducida con datos desechables.
