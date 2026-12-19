# 10 · Instala y retira un paquete de práctica

[← Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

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
