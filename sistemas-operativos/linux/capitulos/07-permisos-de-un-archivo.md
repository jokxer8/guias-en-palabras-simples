# 07 · Entiende los permisos de un archivo

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-archivos-y-actualizaciones.md) · [Siguiente →](08-procesos-y-servicios.md)

## Antes de seguir

Un archivo puede abrirse sin dejarte guardar cambios. Un **permiso** es una regla de acceso: `r` permite leer, `w` escribir y `x` ejecutar un archivo. Volverás al archivo del capítulo 06, pero trabajarás con una copia: `ls -l` muestra sus permisos y `chmod u-w` retira solo el permiso de escritura del propietario. Antes de probar, predice qué letra desaparecerá y cuál debe seguir allí.

**Antes de empezar:** Abre la terminal en Documentos. Trabaja con una copia nueva y como usuario normal. Consulta: [06](06-archivos-y-actualizaciones.md).

**Meta:** Usar una copia de `prueba.txt` de la práctica anterior para leer y cambiar un permiso de forma reversible. **Tiempo estimado:** 12 minutos.

## 1. Lee los permisos de tu copia

**¿Por qué?** Un archivo puede dejarte leer su contenido sin permitirte escribir. La primera pista está en los permisos, no en reinstalar nada.

**¿Para qué?** Para saber qué permisos están asignados al propietario, al grupo y a los demás.

**¿Cómo?** En tu VM Ubuntu, abre una terminal en la carpeta Documentos, como en el [capítulo 06](06-archivos-y-actualizaciones.md). Crea una carpeta de práctica nueva y copia `prueba.txt` dentro con el bloque de esta sección. Si la carpeta ya existe, detente y elige otro nombre nuevo en todo el ejercicio. En la primera columna de `ls -l`, el carácter inicial indica el tipo; los nueve siguientes se leen en tres grupos. Por ejemplo, en `-rw-r--r--`, el propietario puede leer y escribir; el grupo y los demás solo tienen permiso de lectura en esos bits. `x` significa ejecutar en un archivo. Los permisos del directorio y otras reglas también pueden influir en el acceso real.

```bash
mkdir permisos-practica &&
  cp prueba.txt permisos-practica/prueba.txt &&
  ls -l permisos-practica/prueba.txt
```

**¿Cuándo usarlo?** Cuando un archivo está visible pero no puedes cambiarlo, o antes de atribuir el problema a una aplicación.

![Maqueta: -rw-r--r--; rw- · propietario; r-- · grupo; Permisos de ejemplo; r-- · demás; No es una captura.](../assets/07-1-permisos-de-un-archivo.svg)

## 2. Quita y devuelve un solo permiso

**¿Por qué?** Dar acceso total dificulta saber qué arregló el problema y puede abrir archivos a quien no debe.

**¿Para qué?** Para observar un cambio preciso y dejar la copia como estaba.

**¿Cómo?** Trabaja siempre como tu usuario normal, sin `sudo`. Confirma que eres el propietario y que tu copia comienza con `rw-` en ese grupo; si no, no ejecutes el bloque. Los comandos quitan y devuelven solo `w` del propietario (`u`) y consultan el resultado con `test -w`. El archivo original no interviene. No pruebes borrando el archivo: borrar depende también de permisos de la carpeta. No uses `chmod 777` ni `-R` en esta práctica.

```bash
chmod u-w permisos-practica/prueba.txt &&
  ls -l permisos-practica/prueba.txt &&
  if test -w permisos-practica/prueba.txt; then
    printf '%s\n' 'Todavía permite escribir.'
  else
    printf '%s\n' 'No permite escribir.'
  fi

chmod u+w permisos-practica/prueba.txt &&
  ls -l permisos-practica/prueba.txt &&
  if test -w permisos-practica/prueba.txt; then
    printf '%s\n' 'Escritura recuperada.'
  else
    printf '%s\n' 'La copia aún no permite escribir.'
  fi
```

**¿Cuándo usarlo?** Cuando necesites comprobar qué permiso explica un cambio concreto, sin tocar otros archivos.

![Maqueta: Antes · propietario rw-; chmod u-w; No se puede escribir; Después · propietario r--; chmod u+w; Recuperas la escritura.](../assets/07-2-permisos-de-un-archivo.svg)

**Aplica la idea:** partiendo de `-rw-r--r--`, anota el estado antes, después de quitar la escritura al propietario y después de recuperarla. Señala qué bits no deberían cambiar y por qué mirar solo al grupo no demuestra que la orden funcionó.

**Comprueba:** En tu copia, la primera comprobación informa que no se puede escribir y la segunda que se recuperó la escritura. El grupo y los demás no cambian; `Documentos/prueba.txt` queda intacto.

[GNU Coreutils: permisos simbólicos](https://www.gnu.org/software/coreutils/manual/html_node/Setting-Permissions.html)
