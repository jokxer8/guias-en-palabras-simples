# 01 · Tu primer historial local

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: qué cambió](02-compara-tus-cambios.md)

## De qué trata este capítulo

Si guardas una lista nueva encima de la anterior, lo que cambió se pierde. Git conserva puntos del historial para que puedas volver a verlos. En una carpeta de práctica usarás `git init` para iniciar ese historial, `git add` para elegir qué entra en el próximo registro y `git commit` para guardarlo. Todo queda en tu equipo; no necesitas GitHub para esta práctica.

**Meta:** guardar el primer cambio de una lista de tareas y encontrarlo en el historial, sin subir nada a internet.

Antes de escribir la lista, separa las tres acciones: editar cambia el archivo, preparar elige una versión para guardarla y registrar la incorpora al historial. El comando `printf` produce texto y `>` lo escribe en el archivo nuevo. `git status --short` no guarda nada: ayuda a ver en cuál de esos estados estás.

## Una carpeta con historial

**¿Por qué?** Si guardas «Lista final», «Lista final 2» y «Lista definitiva», pronto cuesta recordar qué cambió.

**¿Para qué?** Git permite guardar versiones en el historial sin duplicar el archivo.

**¿Cómo?** Abre la terminal de Linux o macOS, o Git Bash en Windows. Ejecuta `git --version`. Si no responde, consulta la [instalación oficial](https://git-scm.com/install) antes de seguir. En una ubicación de práctica fuera de otros repositorios, crea una carpeta nueva y vacía:

~~~bash
mkdir mi-lista-git && cd mi-lista-git && pwd
~~~

Si ya existe la carpeta, elige otro nombre. Solo si la ruta que ves termina en tu carpeta nueva, ejecuta:

~~~bash
git init
~~~

**¿Cuándo usarlo?** Al empezar un proyecto propio cuyos cambios quieres conservar.

## Tu primer registro

**¿Por qué?** Editar un archivo y registrarlo en Git son acciones distintas.

**¿Para qué?** Un *commit* registra un cambio elegido y un mensaje que explica qué hiciste.

**¿Cómo?** Crea un archivo ficticio, comprueba su estado y prepara únicamente ese archivo. El nombre y el correo de ejemplo se guardan solo en este repositorio; no son credenciales.

~~~bash
printf '%s\n' 'Lista de tareas' '- Revisar la portada' > tareas.txt
git status --short
git add -- tareas.txt
git status --short
git config --local user.name 'Persona de práctica'
git config --local user.email 'practica@example.invalid'
git commit -m 'Crea la lista de tareas'
git log -1 --oneline
git status --short
~~~

**¿Cuándo usarlo?** Cuando terminas un cambio pequeño que puedes explicar en una frase.

~~~mermaid
flowchart LR
 A["Archivo en tu carpeta"] -->|"git add"| B["Cambio preparado"]
 B -->|"git commit"| C["Cambio guardado en el historial"]
 C -->|"git log"| D["Mensaje visible"]
~~~

**Lee el gráfico:** primero editas, luego eliges qué guardar y al final compruebas el registro.

| Momento | Resultado esperado |
|---|---|
| Antes de preparar | `?? tareas.txt`: Git lo ve, pero aún no lo has elegido. |
| Después de preparar | `A  tareas.txt`: archivo nuevo preparado. |
| Después del registro | El historial muestra «Crea la lista de tareas». La última consulta de estado no muestra cambios. |

Si el registro no aparece, detente y lee el error de Git. Si estás siguiendo el ejemplo sin la terminal, anota «solo lectura». Nada se publicó en GitHub.

**Ponlo a prueba:** En una lectura sin terminal, explica en qué momento otra persona que reciba solo el historial podría ver tu tarea. En el laboratorio, escribe una tarea distinta: antes de `git add`, predice qué mostrará el estado y por qué.

**Fuente:** [Tutorial oficial de Git](https://git-scm.com/docs/gittutorial).
