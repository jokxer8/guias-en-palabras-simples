# 08 · Copia por Wi-Fi sin cable de datos

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Enviar y recibir son direcciones opuestas. En esta prueba, primero la consola es **origen** y la computadora recibe una copia; al copiar de vuelta, esos papeles cambian. **FTP** es una forma de trasladar archivos por la red: no prepara la tarjeta ni corrige un volumen que no se reconoce. Una muestra propia pequeña basta para comprobar la dirección de la copia.

**Antes de empezar:** FTP requiere VitaShell ya funcional en red privada. Para copiar de vuelta identifica la nueva sin depender de la original. Consulta: [04](04-almacenamiento.md), [07](07-migra-tu-instalacion.md).

![VitaShell → Red local → Carpeta de respaldo](../assets/08-transferencia-ftp.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** El lector y el USB no son las únicas formas de recuperar archivos.
- **¿Para qué?** Usar VitaShell para leer archivos cuando el lector no ayuda.
- **¿Cómo?** Comprueba que se pueda descargar y verificar un archivo pequeño por FTP.
- **¿Cuándo usarlo?** Cuando no tienes cable de datos o Windows no lee el origen.

## 1. De la Vita al PC: haz el respaldo

1. Con la tarjeta que funciona, conecta la Vita y la PC a la misma red local privada. Abre [VitaShell](https://github.com/TheOfficialFloW/VitaShell).
2. Pulsa **START**, selecciona **FTP** para el botón **SELECT**, cierra el menú y pulsa **SELECT**. Anota la IP y el puerto que aparecen, sin publicarlos.
3. En el cliente FTP de la PC usa esa IP y puerto. Navega a la unidad de origen y selecciona una carpeta local de destino. Haz una prueba con un archivo pequeño. Comprueba que el cliente incluya los archivos ocultos al copiar carpetas.
4. Descarga el contenido de tu unidad, revisa los errores del cliente, compara carpetas y tamaños y cierra el servidor FTP al terminar. No expongas el puerto a Internet: el FTP simple no cifra la conexión.

**Si viniste para hacer el respaldo:** vuelve al [capítulo 07](07-migra-tu-instalacion.md#1-haz-el-respaldo-antes-de-cambiar) y verifica la copia antes de preparar la nueva. No necesitas pasar directamente a la sección siguiente.

## 2. Del PC a la Vita: confirma el destino antes de escribir

Este paso es **opcional** y parte de un respaldo ya verificado en el PC. Úsalo solo si Windows no lee la nueva, pero puedes abrir VitaShell desde otro almacenamiento que funcione sin la original.

1. Apaga la Vita, guarda la tarjeta original e inserta solo la nueva en el adaptador. Arranca en el almacenamiento independiente. Si no abre VitaShell, no sigas con esta ruta.
2. Confirma en la configuración de almacenamiento qué punto de montaje está asignado a SD2Vita y revisa en VitaShell que esa unidad esté disponible y que su capacidad corresponda a la nueva. El nombre y la capacidad por sí solos no bastan si no puedes distinguir el destino.
3. En la misma red local privada, abre FTP como en la sección anterior. Sube un archivo de prueba con un nombre que no exista y verifica que aparece en esa unidad con VitaShell. Si no coincide, cierra FTP y no subas el respaldo.
4. Retira solo ese archivo de prueba y copia a la raíz del destino **el contenido del respaldo**, incluidos los archivos ocultos. Si el cliente avisa de conflictos inesperados, no elijas «sobrescribir todo»: detente y revisa la unidad. Compara los archivos y tamaños de la copia, cierra FTP y sigue la [validación del capítulo 09](09-validacion-final.md).

Si solo puedes acceder a VitaShell con la original puesta, **el respaldo al PC sí puede estar listo, pero la migración no**. Conserva ambas tarjetas sin más cambios hasta tener acceso independiente al destino.

FTP transfiere archivos. No escribe una imagen de disco, no crea una tabla MBR y no repara una tarjeta que la consola no puede montar. Si la nueva no monta, conserva la original y vuelve al diagnóstico. [Referencia comunitaria del menú FTP](https://github.com/hacks-guide/Guide_Vita/blob/master/docs/installing-vitadeploy.md).

## Comprueba que lo entendiste

Antes de tocar el equipo, dibuja dos flechas: respaldo y copia de vuelta. Anota cuál es el origen y el destino de cada flecha. Si pudiste descargar la muestra, pero no sabes dónde llegaría una subida, explica por qué solo una dirección quedó comprobada.

[← Anterior: 07](07-migra-tu-instalacion.md) · [Siguiente: 09 →](09-validacion-final.md)
