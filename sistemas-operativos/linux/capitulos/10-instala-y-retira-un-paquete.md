# 10 · Instala y retira un paquete de práctica

[← Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **actualización y permisos** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`-s` significa simulación; `mktemp -d` crea carpeta nueva; `touch` crea archivo vacío si no existe; `test -f` comprueba archivo regular.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No aplicar instalación fuera de VM; nunca autoremove ni retirar herramientas previas.

## Antes de seguir

En Ubuntu, un **paquete** reúne archivos e información para que el sistema sepa instalarlos y retirarlos. Un **repositorio** es una fuente de paquetes, y la **versión candidata** es la que APT elegiría según la configuración actual. Aquí usarás `command -v` para saber si la terminal encuentra `tree`, `apt-cache policy` para consultar su versión y `apt-get -s` para simular. Si aparece una candidata, predice si eso basta para decir que el programa ya está instalado.

**Antes de empezar:** [06: archivos y actualizaciones](06-archivos-y-actualizaciones.md) y [07: permisos](07-permisos-de-un-archivo.md).

**Meta:** Consultar el origen y probar una instalación reversible en la VM. **Tiempo estimado:** 15 minutos.

## 1. Comprueba el origen y qué se instalaría

- **¿Por qué?** Un paquete es software que tu sistema sabe instalar y retirar; puede depender de otros paquetes.
- **¿Para qué?** Para identificar el origen y revisar cambios antes de aceptarlos.
- **¿Cómo?** Usa Ubuntu en tu VM y revisa la versión candidata de `tree`, una utilidad que lista carpetas como árbol.
- **¿Cuándo usarlo?** Antes de instalar una herramienta nueva o cuando no sabes si ya forma parte de tu sistema.

~~~bash
command -v tree
apt-cache policy tree
apt-get -s install tree
~~~

Si `tree` **ya está instalado** o tiene un ejecutable en tu ruta, no lo retires: practica solo la inspección. Si no hay candidata, revisa conexión y repositorios habilitados; puedes refrescar el índice con `sudo apt update` en tu VM, pero no agregues repositorios externos. `-s` simula: no instala nada. Si propone retirar paquetes, detente.

![Maqueta: inspecciona antes de aceptar. Paquete tree → Origen de candidata → Simula el cambio → Revisa la propuesta.](../assets/10-1-instala-y-retira-un-paquete.svg)

## 2. Instala, prueba y retira solo tu cambio

- **¿Por qué?** Que APT diga que instaló algo no demuestra que puedas usarlo ni que el retiro vuelva el sistema exactamente al estado anterior.
- **¿Para qué?** Para comprobar una instalación y su retirada con evidencias separadas.
- **¿Cómo?** Instala solo si la simulación es aceptable, prueba sobre una carpeta propia y revisa de nuevo antes de retirar.
- **¿Cuándo usarlo?** En la VM de laboratorio, cuando `tree` no existía antes de empezar.

1. Ejecuta `sudo apt install tree`. Lee el resumen antes de aceptar. Si la operación difiere de la esperada, cancela.
2. Crea una carpeta temporal con un archivo vacío y comprueba que aparece en el árbol:

~~~bash
practica=$(mktemp -d) && touch "$practica/nota.txt" && tree "$practica"
~~~

3. Si instalaste `tree` para este ejercicio, ejecuta `apt-get -s remove tree`. Si propone retirar otros paquetes, detente. Si solo retira lo esperado, ejecuta `sudo apt remove tree` y vuelve a leer antes de aceptar. No uses `autoremove` ni purgues configuraciones para esta práctica.
4. Comprueba con `apt-cache policy tree` y, después, `test -f "$practica/nota.txt" && printf '%s\n' 'Mi archivo sigue aquí'` en la misma terminal. La versión candidata puede seguir disponible aunque el paquete ya no esté instalado. `remove` puede conservar configuraciones y dependencias; no digas que dejó el sistema idéntico.

![Maqueta: comprueba qué quedó. tree funciona → Retiro revisado → Ejecutable ausente → Archivo propio intacto.](../assets/10-2-instala-y-retira-un-paquete.svg)

**Aplica la idea:** si la simulación propone retirar otro paquete o `tree` ya estaba presente, indica qué comprobación puedes guardar sin modificar la VM y por qué la ruta de instalación y retiro no corresponde.

**Comprueba:** anota origen, versión, resultado de la prueba y estado del paquete al terminar. Si no instalaste nada, marca «solo inspección» y explica por qué.

[Canonical: gestión de paquetes en Ubuntu](https://documentation.ubuntu.com/server/how-to/software/package-management/)

[← Capítulo 09](09-lee-registros.md) · [Volver al índice](../README.md)

[Siguiente: capítulo 11](11-comprueba-espacio-y-recupera-una-copia.md)

## Comprueba tu autonomía

**Datos para las actividades:** Fichas: command -v tree → /usr/bin/tree; candidata 2.1; simulación propone instalar ejemplo y dependencia libejemplo, retirar auxiliar-ajeno. Caso alternativo tree no localizado.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Distingue salida de `command -v` de versión candidata en una ficha simulada. | Dos columnas separadas de ejecutable localizado y candidata, con explicación de cómo se obtuvo cada dato. |
| Intermedia · transfiere | Revisa una simulación sin aprobar instalación: lista cambios previstos y detecta dependencias. | Lista de cambios de la simulación y destino; marca dependencias y retiros inesperados sin autorizar cambios. |
| Difícil · decide | Caso: tree ya estaba presente o simulación propone quitar dos paquetes ajenos. Decide qué no tocar y qué evidencia guardar. | Registro de las dos condiciones de detención, alternativa de inspección y evidencia conservada; no afirma que instaló o retiró nada. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-10) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-10).

**Recuperación activa:**

- **24 horas:** Una simulación instala dos paquetes y retira la biblioteca de otra aplicación: explica qué evidencia necesitas antes de autorizarla.
- **7 días después de completar el módulo:** resuelve [el caso de recuperación del módulo 04](../EVALUACIONES-ACUMULATIVAS.md#recuperación-04); cuenta el intervalo desde el cierre del tramo, no desde sus capítulos anteriores.
- **30 días después de completar el módulo:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-04); cuenta el intervalo desde el cierre del tramo. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 04. Intenta [la evaluación acumulativa del módulo 04](../EVALUACIONES-ACUMULATIVAS.md#módulo-04) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-04) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](11-comprueba-espacio-y-recupera-una-copia.md).
