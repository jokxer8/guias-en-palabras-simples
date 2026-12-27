# 04 · Instala Linux en una máquina virtual y comprueba que arranca

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](03-descarga-y-verifica-la-iso.md) · [Siguiente →](05-identifica-un-dispositivo.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **ISO y disco virtual** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Anfitrión es el equipo real, invitado el sistema dentro de la VM; una instantánea no es copia independiente.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No conectar discos físicos, no cambiar particiones del anfitrión; lectura es válida pero no implica instalación.

## Antes de seguir

En el capítulo anterior verificaste un disco de instalación en forma de archivo. Ahora VirtualBox lo conectará a la **máquina virtual** como una unidad de instalación. La ISO es el medio de entrada; el **disco virtual**, un archivo separado que la VM trata como un disco, es el destino. Imagina que quitas la ISO después de instalar: si aparece el escritorio y conserva tu nota tras reiniciar, arrancaste desde el destino correcto.

**Antes de empezar:** Identifica la ISO verificada y confirma que puedes usar VirtualBox y un disco virtual nuevo; si no, lectura. Consulta: [03](03-descarga-y-verifica-la-iso.md).

**Meta:** instalar Ubuntu Desktop en un disco virtual vacío y arrancar sin la ISO. Esta ruta es para un equipo x86-64 con VirtualBox ya instalado, espacio libre suficiente y la ISO verificada del capítulo 03. **Tiempo estimado:** 25–45 minutos, según el equipo.

**Si todavía no tienes VirtualBox:** consulta el [manual de instalación de Oracle](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/installation.html) para tu sistema anfitrión. Si el equipo es administrado por otra persona, no tienes permisos o la plataforma no es compatible con esta ruta, sigue las maquetas como lectura. No cambies la configuración del equipo a ciegas para continuar.

## 1. Prepara un equipo de práctica dentro del tuyo

**¿Por qué?** El instalador necesita un disco donde escribir. Si creas uno virtual nuevo, no tienes que tocar las particiones de tu equipo.

**¿Para qué?** Para practicar la instalación y repetirla si algo sale mal, conservando tu sistema habitual.

**¿Cómo?** En VirtualBox crea una VM llamada `Ubuntu-practica`. Selecciona la ISO verificada y omite la instalación desatendida para recorrer el asistente paso a paso. Crea un **disco virtual nuevo** en vez de adjuntar un disco existente. Usa los requisitos de la edición de Ubuntu como punto de partida y conserva memoria y espacio suficientes para tu sistema anfitrión. Si tu equipo no tiene margen para ambos, detente y usa solo la prueba del capítulo 02. No conectes discos físicos ni USB a la VM. Puedes dejar la red en NAT, sin redirecciones de puertos; no necesitas carpetas compartidas para esta práctica.

**¿Cuándo usarlo?** Si quieres aprender a instalar Linux sin dedicarle un disco físico. Una VM no permite sacar conclusiones sobre el Wi-Fi físico o el rendimiento nativo del equipo.

![Maqueta de VirtualBox: la máquina anfitriona conserva su disco; el invitado ve la ISO y un único disco virtual nuevo.](../assets/04-1-disco-virtual.svg)

## 2. Instala en el disco virtual y arranca sin la ISO

**¿Por qué?** La pantalla del instalador puede aparecer incluso sin haber instalado nada. El inicio sin la ISO demuestra que el disco virtual quedó preparado.

**¿Para qué?** Para confirmar que puedes entrar al sistema y que tus archivos sobreviven a un reinicio.

**¿Cómo?** Abre el instalador interactivo **dentro de la ventana de VirtualBox**, configura idioma y teclado, y revisa el destino. Solo puedes elegir «Borrar disco e instalar Ubuntu» **si estás dentro de la VM y el único destino coincide con el disco virtual nuevo** que acabas de crear. Si ves otro disco, no puedes reconocer el destino o estás en una instalación arrancada en el equipo físico, cancela. Completa el asistente con una cuenta de práctica; no uses ni compartas tus credenciales habituales. Al terminar, reinicia según indique el instalador. Si vuelve a abrirse el instalador, apaga la VM y retira la ISO de su unidad óptica virtual en **Configuración → Almacenamiento**. No desconectes el disco virtual. Inicia de nuevo, entra al escritorio y crea `prueba.txt` en Documentos. Reinicia otra vez y vuelve a abrir el archivo.

**¿Cuándo usarlo?** Después de una primera instalación en VM o cuando el arranque regresa al instalador en vez de mostrar el inicio de sesión.

![Maqueta de Almacenamiento y primer arranque: la unidad óptica queda vacía, el disco virtual sigue conectado y el escritorio vuelve a abrir prueba.txt.](../assets/04-2-primer-arranque.svg)

**Aplica la idea:** si en el primer reinicio vuelve el instalador, identifica en el dibujo cuál de los dos medios revisarías primero y cómo explicarías la diferencia entre el disco virtual y la ISO.

**Comprueba:** la ISO está retirada, Ubuntu abre el escritorio desde el disco virtual y `prueba.txt` sigue ahí. Si no arranca, registra qué pantalla apareció. No cambies particiones ni ajustes del equipo anfitrión para resolverlo.

[Ubuntu: asistente de instalación](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/) · [VirtualBox: crear una VM](https://docs.oracle.com/en/virtualization/virtualbox/7.1/user/Introduction.html) · [VirtualBox: almacenamiento virtual](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/working-with-vms.html)

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Dibuja ISO verificada, disco virtual nuevo de 32 GB y disco anfitrión 512 GB. En una maqueta: arranque desde ISO muestra «Probar/Instalar»; disco instalado guarda nota «aula».

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Dibuja ISO, disco virtual nuevo y disco físico; marca qué medio recibe escrituras. | Diagrama que identifica medio de instalación, destino y medio que debe permanecer fuera de la operación. |
| Intermedia · transfiere | Con una maqueta de arranque, predice qué cambia cuando retiras la ISO. | Predicción de pantalla antes/después de retirar la ISO y distinción entre el arranque y la instalación. |
| Difícil · decide | Diseña una ficha de persistencia para una nota creada en la VM antes y después de reiniciar; si falta capacidad o permisos, documenta bloqueo. | Ficha con estado de arranque, prueba del archivo antes y después, y bloqueo explícito si la VM no está disponible. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-04) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-04).

**Recuperación activa:**

- **24 horas:** Una VM ficticia arranca sin ISO pero nota vacía. Explica qué prueba pasó y cuál falló.
- **7 días después de completar el módulo:** resuelve [el caso de recuperación del módulo 02](../EVALUACIONES-ACUMULATIVAS.md#recuperación-02); cuenta el intervalo desde el cierre del tramo, no desde sus capítulos anteriores.
- **30 días después de completar el módulo:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-02); cuenta el intervalo desde el cierre del tramo. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 02. Intenta [la evaluación acumulativa del módulo 02](../EVALUACIONES-ACUMULATIVAS.md#módulo-02) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-02) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](05-identifica-un-dispositivo.md).
