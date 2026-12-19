# 04 · Conecta entrada y salida con tuberías

[← Capítulo 03](03-guarda-un-valor-en-una-variable.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Tienes una lista de tareas. En vez de copiar las pendientes a otro archivo, deja que un comando entregue esos datos al siguiente.

Sigue una línea de principio a fin. `printf` genera texto; `grep` se queda con las líneas que encajan con una regla y `wc -l` cuenta las que recibe. En la regla `^pendiente:`, `^` exige el comienzo de la línea. Si una tarea se llama `hecho: antes estaba pendiente: revisar`, predice si el filtro la deja pasar antes de leer la práctica.

**Meta:** Filtra una lista y cuenta coincidencias sin crear archivos.  
**Antes de empezar:** Usa Bash y datos inventados. Este ejercicio no escribe archivos.

## 1. Pasa texto de un programa a otro

- **¿Por qué?** La salida normal de un comando puede convertirse en la entrada del siguiente.
- **¿Para qué?** Combinar herramientas pequeñas sin copiar resultados a mano.
- **¿Cómo?** El símbolo `|` conecta la salida normal del comando de la izquierda con la entrada normal del de la derecha.
- **¿Cuándo usarlo?** Cuando quieres seleccionar, contar u ordenar lo que produjo otro comando.

```mermaid
flowchart LR
    A["printf genera tres líneas"] --> B["grep conserva dos"] --> C["wc cuenta las líneas recibidas"]
```

**El recorrido en texto:** printf genera tres líneas → grep conserva dos → wc cuenta las líneas recibidas.

## Práctica

Primero mira qué líneas selecciona el filtro; después cuenta únicamente esas líneas.

```bash
printf '%s\n' 'pendiente: leer' 'hecho: probar' 'pendiente: revisar' | grep '^pendiente:'
printf '%s\n' 'pendiente: leer' 'hecho: probar' 'pendiente: revisar' | grep '^pendiente:' | wc -l
```

La primera orden muestra dos líneas; la segunda debe dar `2` (puede traer espacios al inicio). Inventa una lista donde solo un renglón empiece por `pendiente:` y otro mencione la misma palabra en mitad de la frase. Cambia los datos del ejemplo y comprueba que el contador vale 1. Explica por qué la otra línea no cuenta.

## Un paso más

Los mensajes de error no pasan por `|` de forma predeterminada. Un `0` del contador significa cero líneas recibidas, no demuestra que todo lo anterior se ejecutó correctamente.

**Fuente de consulta:** [Manual de GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).

[Siguiente: 05 · Lee el resultado de un comando con su código de salida](05-lee-el-codigo-de-salida.md)
