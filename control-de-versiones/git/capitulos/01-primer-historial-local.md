# 01 · Tu primer historial local

[← Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: qué cambió](02-compara-tus-cambios.md)

## Guardar versiones sin crear copias

Si guardas una lista nueva encima de la anterior, lo que cambió puede perderse. Git conserva registros que podrás consultar más adelante. La meta de hoy es guardar un primer cambio y encontrarlo en el historial, sin publicar nada.

Antes, sigue [la preparación de carpeta y terminal](../PREPARA-TU-ENTORNO.md). Recuerda: ¿qué función tiene el editor y cuál la terminal? No necesitas una cuenta, ni internet, ni saber programar. Solo usa la carpeta recién comprobada, fuera de otros repositorios.

## Paso 1 · Inicia el repositorio

git es el programa, init la instrucción que inicia el historial de la carpeta actual. No cambia el contenido de tus archivos. Git prepara una carpeta interna .git donde guarda su información; no la edites manualmente.

~~~bash
git init
git status --short
~~~

status --short muestra un resumen de los cambios. Si no hay archivos, no esperas líneas de cambios. Comprueba que init terminó correctamente antes de continuar.

## Paso 2 · Edita tu lista

Con el editor (no la terminal), crea tareas.txt dentro de la carpeta de práctica. Escribe dos líneas, por ejemplo «Lista de tareas» y «Revisar la portada», y guarda. Comprueba que el nombre real es tareas.txt, no tareas.txt.txt. Predice: ¿Guardar en el editor significa que ya existe un registro en Git?

~~~bash
git status --short
~~~

Debes ver ?? tareas.txt. Los signos ?? señalan un archivo que Git detecta pero aún no sigue. Si no aparece, revisa si guardaste en la carpeta correcta.

## Paso 3 · Elige lo que quieres registrar

add prepara el contenido actual del archivo; -- es un separador que indica que lo que sigue es un nombre de archivo. Las opciones comienzan con guiones; los espacios separan las piezas. No estás enviando el archivo a internet.

~~~bash
git add -- tareas.txt
git status --short
~~~

Espera A  tareas.txt: A indica que el archivo nuevo fue preparado. Si editas otra vez después de añadirlo, hace falta decidir qué versión quieres preparar; aprenderás a comparar las versiones en el próximo capítulo.

## Paso 4 · Registra un cambio con un mensaje

commit registra la versión preparada, y -m es una opción corta que recibe el mensaje. Las comillas mantienen un mensaje con espacios como un solo valor. Antes, configura solo la identidad ficticia de este repositorio (no son credenciales). config modifica ajustes; --local restringe el cambio al repositorio actual; user.name y user.email son los nombres de las dos opciones. No uses --global.

~~~bash
git config --local user.name 'Persona de práctica'
git config --local user.email 'practica@example.invalid'
git commit -m 'Crea la lista de tareas'
~~~

Si falla, lee el mensaje. «nothing to commit» señala que no hay cambios preparados; revisa status. Un error de identidad exige verificar la configuración local, no introducir contraseñas.

## Paso 5 · Comprueba el historial

log muestra el historial; -1 pide el registro más reciente; --oneline muestra una línea breve. El identificador de la izquierda es distinto para cada registro. No necesitas memorizarlo.

~~~bash
git log -1 --oneline
git status --short
~~~

Espera un registro con «Crea la lista de tareas» y ninguna línea de estado. Guarda la salida como evidencia de tu práctica. No confundas silencio con error: aquí indica que no hay cambios a mostrar.

~~~mermaid
flowchart LR
 A["Archivo en tu carpeta"] -->|"git add"| B["Cambio preparado"]
 B -->|"git commit"| C["Cambio guardado en el historial"]
 C -->|"git log"| D["Mensaje visible"]
~~~

Usa Git cuando quieras conservar versiones pequeñas que puedas explicar; no es un sustituto de una copia de seguridad y esta práctica no comparte nada con otras personas.

## Prácticas independientes

Usa una carpeta ficticia nueva por reto o realiza el ejercicio en papel. Conserva tus predicciones antes de consultar resultados; no publiques nada, no uses configuración global ni archivos reales.

| Nivel | Situación | Entregable y criterio |
|---|---|---|
| Fácil | Una lista de compras se creó pero aún no se registró. Guarda una primera versión con un mensaje claro. | Captura o transcripción del estado antes y después de preparar, mensaje y estado final sin cambios. |
| Intermedia | En una carpeta nueva hay dos archivos ficticios (agenda.txt y borrador.txt); hoy solo debe quedar registrada la agenda. | Historial con un único registro que contiene agenda.txt, y estado que muestre que borrador.txt sigue sin seguimiento. Explica por qué no preparaste ambos. |
| Difícil | En una carpeta de práctica debes registrar una lista y luego agregar otra línea en un segundo registro. Una persona del equipo solicita saber cuál registro corresponde a cada cambio. | Dos mensajes distintos en historial (usa log --oneline sin -1 para ver ambos), estado limpio y explicación por qué el archivo se prepara de nuevo tras editar. No copies la solución. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

### Autoevaluación y repaso

Anota si comprendiste los tres estados (editado, preparado, registrado); si puedes comprobar cada transición; si resolviste con ninguna pista / una / varias / solución / repetición.
- 24 horas: En una maqueta de lista de música, anota estado antes/después de preparar canción.txt y después de registrar.
- 7 días: Registra lista.txt y luego añade una nueva línea sin preparar; indica dónde está la edición y cómo guardarla.
- 30 días: En una carpeta con agenda.txt y privado.txt ficticios sin seguimiento, registra solo agenda.txt; demuestra qué quedó fuera.

**Validación 3.0:** revisión documental y comprobación técnica descrita al cierre de este capítulo; validación pedagógica pendiente.

**Fuentes:** [Tutorial oficial](https://git-scm.com/docs/gittutorial) · [Estado](https://git-scm.com/docs/git-status) · [Configuración](https://git-scm.com/docs/git-config) · [Historial](https://git-scm.com/docs/git-log).

**Comprobación 3.0 (27/12/2026):** Git 2.56.1 en Linux, tres casos en carpetas temporales independientes: archivo único, selección de agenda sin incluir borrador y dos registros con estado final limpio. Comprobados estados e historial; Windows/macOS y validación pedagógica pendientes.


**Recorrido de comprobación:** [Evaluación 01–03](../EVALUACION-ACUMULATIVA.md#tramo-01-03). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 02](02-compara-tus-cambios.md).
