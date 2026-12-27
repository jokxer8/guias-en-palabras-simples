# 07 · Entiende los permisos de un archivo

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-archivos-y-actualizaciones.md) · [Siguiente →](08-procesos-y-servicios.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **ruta y propietario** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`&&` continúa solo si lo anterior funciona; `test -w` pregunta si puede escribirse según la cuenta; `u+w` devuelve escritura al propietario.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Nunca chmod 777, recursividad ni sudo; una prueba como root no representa usuario normal.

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

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Copia propia ficticia con modo -rw-r--r--; cambia escritura del propietario; segunda copia -rw-------. Una cuenta lectora tiene archivo r-- pero la carpeta no le permite atravesarla.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Dibuja los tres grupos de bits y predice cuál cambia al quitar escritura de propietario. | Esquema de propietario, grupo y otros con predicción antes de modificar la copia. |
| Intermedia · transfiere | Crea otra copia ficticia y registra permisos antes/después/restaurados mediante la práctica guiada. | Tres registros de permisos (inicial, modificado y recuperado), identificando archivo de práctica; si no ejecutado, indicar simulación. |
| Difícil · decide | Una cuenta puede leer un archivo pero no acceder a su carpeta: redacta la verificación y qué queda pendiente según reglas de acceso. | Hipótesis sobre paso a la carpeta y lectura del archivo; especifica qué observarías y qué no puede demostrarse con los bits solos. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-07) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-07).

**Recuperación activa:**

- **24 horas:** Carpeta ficticia permite atravesar pero archivo niega lectura: distingue la prueba que hay que revisar de la del caso anterior.
- **7 días (repaso individual):** Copia propia ficticia -rw-r-----, cuenta normal y propietaria. Predice el modo al retirar solo escritura del propietario y restaurarla; dibuja tres grupos de permisos y explica qué consulta comprueba acceso real.
- **30 días (repaso individual):** Un lector autorizado recibe permiso denegado. El archivo muestra -rw-r----- y el lector pertenece al grupo; la carpeta del recorrido no permite atravesarla. Formula hipótesis y evidencia que revisarías antes de cambiar permisos del archivo. No amplíes permisos.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-07).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](08-procesos-y-servicios.md).
