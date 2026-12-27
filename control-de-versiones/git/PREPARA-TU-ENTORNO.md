# Antes del capítulo 01 · Prepara una carpeta local

[Portada](README.md) · [Capítulo 01](capitulos/01-primer-historial-local.md)

Git permite guardar versiones de archivos localmente. GitHub es un servicio en línea que puede recibir esos registros más adelante; no lo necesitas hoy. Un repositorio es una carpeta con información de historial y archivos de trabajo. Usa datos inventados.

Crea con el explorador de archivos una carpeta vacía y nueva (por ejemplo mi-lista-git), fuera de repositorios y carpetas sincronizadas de trabajo. No actúes sobre una carpeta real. Abre un editor de texto plano reconocido en tu equipo. Un archivo de texto tiene extensión .txt; comprueba que la extensión se ve en el explorador. Guardar en el editor modifica tu archivo, no el historial de Git.

La terminal es la ventana donde escribes instrucciones. Para Linux/macOS usa su terminal y para Windows Git Bash si ya está instalado. Puedes abrir Git Bash desde tu carpeta nueva o navegar a ella con cd: escribe cd, un espacio, y la ruta de la carpeta entre comillas si hay espacios. cd significa cambiar de directorio. Una ruta indica dónde está una carpeta. No pegues un indicador de terminal ni caracteres de esta explicación como comandos.

~~~bash
pwd
git --version
~~~

pwd muestra la carpeta actual; git solicita el programa y --version es una opción que pide su versión (los dos guiones introducen una opción larga). Si pwd no termina en la carpeta nueva, detente; si git no responde, consulta [instalación oficial](https://git-scm.com/install). En lectura, puedes practicar sin ejecutar.

Para confirmar que no estás dentro de otro repositorio, consulta:

~~~bash
git status
~~~

status pregunta por el estado sin modificar nada. Solo continúa si indica que no estás en un repositorio. Si devuelve información de un repositorio existente, elige otra carpeta. Si una orden falla, no sigas con la siguiente. Al terminar la sesión puedes cerrar la terminal y el editor; conserva la carpeta y el archivo para reabrirlos en el siguiente capítulo.

[Manual de Git](https://git-scm.com/docs/gittutorial) · [Capítulo 01](capitulos/01-primer-historial-local.md)
