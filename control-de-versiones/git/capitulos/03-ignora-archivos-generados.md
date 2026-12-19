# 03 · Ignora archivos generados sin perderlos

[← Capítulo 02](02-compara-tus-cambios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 04](04-crea-una-rama-local.md)

Los informes temporales se mezclan con tu lista de tareas. No necesitas borrarlos para que Git deje de sugerirlos.

**Meta:** Evita que salidas reproducibles entren al historial.  
**Antes de empezar:** Con el repositorio de práctica del capítulo 02, confirma con `git status --short` que no hay cambios pendientes. Si ya existe `.gitignore` o `salida-practica`, detente: no los sobrescribas.

`.gitignore` es un archivo de reglas, no un comando para eliminar cosas. `git check-ignore -v` le pregunta a Git qué regla hizo que ignore una ruta; `git status --short` permite ver el efecto. La regla de este ejemplo solo cubre los archivos nuevos dentro de la carpeta indicada.

## 1. Decide qué debe quedarse fuera

- **¿Por qué?** Un informe que se puede regenerar no es lo mismo que el archivo que lo produce.
- **¿Para qué?** Mantener pequeño y legible el historial.
- **¿Cómo?** Crea una regla `/salida-practica/` en `.gitignore`. La barra inicial la limita a la raíz; la final indica una carpeta.
- **¿Cuándo usarlo?** Cuando una herramienta genera archivos desechables o repetitivos.

```mermaid
flowchart LR
    A["Archivo nuevo"] --> B["¿Coincide con la regla?"] --> C["Git lo omite; sigue en disco"]
```

**El recorrido en texto:** Archivo nuevo → ¿Coincide con la regla? → Git lo omite; sigue en disco.

## Práctica

Crea una carpeta nueva, una salida inventada y la regla; ejecuta estas líneas por orden, deteniéndote si falla la creación.

```bash
mkdir salida-practica &&
printf '%s\n' 'Informe inventado' > salida-practica/informe.txt &&
printf '%s\n' '/salida-practica/' > .gitignore &&
git check-ignore -v -- salida-practica/informe.txt &&
git status --short
```

Comprueba que Git muestra la regla y que el estado señala `.gitignore` como nuevo, no el informe. Abre el informe para ver que sigue ahí. Si coincide, registra solo la regla con `git add -- .gitignore` y `git commit -m 'Ignora la salida del ejercicio'`.

**Ponlo a prueba:** Predice si la regla también ignoraría una nota llamada `informe.txt` guardada en la raíz, fuera de `salida-practica`. Explica qué parte de la regla respalda tu respuesta antes de comprobarla.

## Un paso más

`.gitignore` no retira del historial un archivo ya registrado ni protege secretos. Este ejercicio solo trabaja con archivos nuevos.

**Fuente de consulta:** [Manual oficial de Git](https://git-scm.com/docs/gitignore).
