# 02 · Mantén juntas las palabras con comillas

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Anterior: tu primer comando](01-que-es-bash.md)

## Antes de seguir

Piensa en un formulario con una casilla para cada dato. Bash llama **argumento** a cada dato que entrega al comando. Sin comillas, los espacios aquí separan palabras; con comillas simples, las palabras llegan juntas. Los corchetes de `printf` hacen visibles esas casillas: predice cuántos pares de corchetes verás antes de usarlo.

**Meta:** predecir cuántos trozos de texto recibe un comando según uses o no comillas.

## Antes de empezar

Si escribes `dos palabras`, tú ves una frase, pero Bash puede entregarle al comando dos datos separados. Cada dato se llama **argumento**. Vas a usar comillas simples para que Bash mantenga las dos palabras juntas y `printf` para comprobar lo que recibió. Los corchetes de la salida sirven para contar: un par por cada dato.

## Una frase puede llegar como uno o dos datos

**¿Por qué?** Para ti «dos palabras» es una frase. Sin comillas, Bash interpreta el espacio como separación entre dos palabras de la orden.

**¿Para qué?** Las comillas te ayudan a pasar una frase o un nombre de archivo con espacios como un solo dato. Cada dato que entregas al comando se llama *argumento*.

**¿Cómo?** En una sesión Bash como la del capítulo 01, ejecuta las dos líneas. El formato rodea cada texto con corchetes para ayudarte a verlo; no modifica archivos.

~~~bash
printf '[%s]\n' dos palabras
printf '[%s]\n' 'dos palabras'
~~~

La primera línea le da a `printf` dos textos separados; repite el formato para el segundo. La segunda línea le da un solo texto.

| Entrada después del formato | Salida esperada |
|---|---|
| Sin comillas | «[dos]» y «[palabras]», en líneas separadas. |
| Con comillas | «[dos palabras]», en una sola línea. |

**¿Cuándo usarlo?** Cuando una frase, un título o un nombre de archivo con espacios debe tratarse como una sola pieza.

~~~mermaid
flowchart LR
 A["dos palabras"] -->|"sin comillas"| B["dos datos"]
 A -->|"con comillas"| C["un solo dato"]
~~~

**Comprueba:** predice la salida con «informe semanal» y repite la prueba con y sin comillas. Debes poder señalar cada argumento por separado. Más adelante veremos por qué las comillas simples y dobles no siempre hacen lo mismo.

**Fuente:** [Comillas en el manual oficial de GNU Bash](https://www.gnu.org/software/bash/manual/html_node/Quoting.html).

[Siguiente: capítulo 03](03-guarda-un-valor-en-una-variable.md)
