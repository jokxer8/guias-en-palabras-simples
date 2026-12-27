# 06 · Encuentra tus archivos y actualiza tus aplicaciones

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-identifica-un-dispositivo.md) · [Siguiente →](07-permisos-de-un-archivo.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **disco virtual y carpeta de prueba** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`cd` cambia la carpeta; `$(...)` sustituye salida de un comando; las comillas mantienen un nombre con espacios.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Usa solamente VM propia; no hay que actualizar para demostrar lectura de ruta.

## Antes de seguir

Encontrarás el mismo archivo por dos caminos. El explorador muestra carpetas con ventanas; la **terminal** trabaja desde una carpeta actual y recibe órdenes de texto. `pwd` te dice en qué carpeta estás y `ls` te dice qué contiene. Si `prueba.txt` no sale en la lista, primero contrasta la ruta, no borres ni reinstales nada. Luego distinguirás actualizar paquetes de pasar a otra versión de Ubuntu.

**Antes de empezar:** Arranca Ubuntu en la VM y localiza `prueba.txt`; si falta, créalo como en el 04. Consulta: [04](04-instala-linux-en-una-maquina-virtual.md).

**Meta:** Ubicar el archivo del capítulo 04 y distinguir las actualizaciones ordinarias de un salto a otra versión de Ubuntu. **Tiempo estimado:** 15 minutos, sin contar descargas.

## 1. Encuentra el mismo archivo desde dos lugares

**¿Por qué?** La terminal ejecuta los comandos desde una carpeta. Si no sabes cuál es, un archivo puede parecer perdido.

**¿Para qué?** Para conectar lo que ves en el explorador con la ruta que usa la terminal.

**¿Cómo?** Dentro de Ubuntu, abre **Archivos → Documentos** y localiza `prueba.txt`. Abre esa carpeta en una terminal desde su menú contextual si está disponible. Allí escribe `pwd` para ver la ruta actual y `ls` para listar el contenido. Si no existe esa opción, abre la terminal normal y usa `cd "$(xdg-user-dir DOCUMENTS)"` para entrar a la carpeta Documentos de tu cuenta. Si el comando falla, vuelve al explorador y comprueba el nombre real; no adivines la ruta ni uses permisos de administrador.

**¿Cuándo usarlo?** Cuando necesitas encontrar un archivo de trabajo o confirmar desde qué carpeta estás ejecutando un comando.

![Maqueta: Archivos; Documentos / prueba.txt; Abre la carpeta de usuario; Terminal; pwd → ruta; ls → archivos; Busca prueba.txt en la lista.](../assets/06-1-archivos-y-actualizaciones.svg)

## 2. Actualiza sin cambiar de versión de Ubuntu

**¿Por qué?** Actualizar un programa y migrar a otra versión del sistema son acciones distintas, aunque ambas se llamen «actualización».

**¿Para qué?** Para aplicar mejoras ordinarias sin iniciar una migración accidental.

**¿Cómo?** En tu VM abre **Actualización de software** (*Software Updater*) desde el menú. Deja que busque y revisa la lista; aplica las actualizaciones ordinarias si estás en la VM de práctica y sabes qué se instalará. El centro de aplicaciones (*App Center*) puede gestionar actualizaciones de aplicaciones que distribuye, como los paquetes snap; no sustituye la revisión de actualizaciones del sistema. Si ves un aviso para cambiar a otra versión de Ubuntu, ciérralo para esta práctica. Reinicia solo la VM si el actualizador lo pide, vuelve a abrir `prueba.txt` y anota si hubo actualizaciones o si ya estaba al día. Si la red falla o no tienes permiso, anota el mensaje y no agregues repositorios.

**¿Cuándo usarlo?** Para mantenimiento normal de Ubuntu Desktop. Trata el cambio completo de versión como una tarea aparte, con un respaldo verificado.

![Maqueta: Actualización ordinaria; Revisa los paquetes; Misma versión de Ubuntu; Nueva versión de Ubuntu; No iniciar en esta práctica; Requiere un plan aparte.](../assets/06-2-archivos-y-actualizaciones.svg)

**Aplica la idea:** el explorador muestra el archivo y `ls` no. Dibuja las dos rutas posibles y explica qué dato de `pwd` usarías para decidir si basta con cambiar de carpeta.

**Comprueba:** Puedes señalar `prueba.txt` desde Archivos y desde la terminal y explicar qué actualizaste. Si solo comprobaste la lista, registra «revisado, no instalado».

[Canonical: instala y actualiza Ubuntu Desktop](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/) · [Canonical: cambiar de versión de Ubuntu](https://ubuntu.com/desktop/docs/en/latest/how-to/upgrade-ubuntu-desktop/)

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Maqueta: /home/alumno/Documentos/prueba.txt y /home/alumno/Descargas/prueba.txt. Avisos: «actualización editor 1.2», «nueva versión Ubuntu», «falló conexión al repositorio».

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice dónde aparecerá `prueba.txt` al abrir Documentos y usar `pwd` y `ls`. Guarda ambas observaciones. | Ruta esperada de Documentos y resultado de las dos consultas, o ficha de lectura si no hay VM. |
| Intermedia · transfiere | Compara dos directorios con un archivo homónimo: diseña cómo distinguirlos por ruta. | Dos rutas completas anotadas para distinguir archivos homónimos; justificación que no depende solo del nombre. |
| Difícil · decide | Clasifica tres avisos ficticios: actualización de paquete, cambio de versión y error de red; decide qué posponer. | Tres avisos clasificados por tipo y decisión motivada para cada uno sin agregar fuentes de paquetes. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-06) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-06).

**Recuperación activa:**

- **24 horas:** En /home/alumno hay lista.txt y en Documentos otro con el mismo nombre: qué consulta distingue ambas rutas sin tocar los datos?
- **7 días después de completar el módulo:** resuelve [el caso de recuperación del módulo 03](../EVALUACIONES-ACUMULATIVAS.md#recuperación-03); cuenta el intervalo desde el cierre del tramo, no desde sus capítulos anteriores.
- **30 días después de completar el módulo:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-03); cuenta el intervalo desde el cierre del tramo. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 03. Intenta [la evaluación acumulativa del módulo 03](../EVALUACIONES-ACUMULATIVAS.md#módulo-03) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-03) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](07-permisos-de-un-archivo.md).
