# 08 · Copia por Wi-Fi sin cable de datos

[← Catálogo](../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

![VitaShell → Red local → Carpeta de respaldo](../assets/08-transferencia-ftp.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** El lector y el USB no son las únicas formas de recuperar archivos.
- **¿Para qué?** Usar VitaShell para leer archivos cuando el lector no ayuda.
- **¿Cómo?** Comprueba que se pueda descargar y verificar un archivo pequeño por FTP.
- **¿Cuándo usarlo?** Cuando no tienes cable de datos o Windows no lee el origen.

## VitaShell por FTP

1. Con la tarjeta que funciona, conecta la Vita y la PC a la misma red local privada. Abre [VitaShell](https://github.com/TheOfficialFloW/VitaShell).
2. Pulsa **START**, selecciona **FTP** para el botón **SELECT**, cierra el menú y pulsa **SELECT**. Anota la IP y el puerto que aparecen, sin publicarlos.
3. En el cliente FTP de la PC usa esa IP y puerto. Navega a la unidad de origen y selecciona una carpeta local de destino. Haz una prueba con un archivo pequeño. Comprueba que el cliente incluya los archivos ocultos al copiar carpetas.
4. Descarga el contenido de tu unidad, revisa los errores del cliente, compara carpetas y tamaños y cierra el servidor FTP al terminar. No expongas el puerto a Internet: el FTP simple no cifra la conexión.

FTP transfiere archivos. No escribe una imagen de disco, no crea una tabla MBR y no repara una tarjeta que la consola no puede montar. Si la nueva no monta, conserva la original y vuelve al diagnóstico. [Referencia comunitaria del menú FTP](https://github.com/hacks-guide/Guide_Vita/blob/master/docs/installing-vitadeploy.md).

## Comprueba que lo entendiste

Comprueba que se pueda descargar y verificar un archivo pequeño por FTP. Si algo no coincide, anota el punto exacto antes de pasar al siguiente paso.

[← Anterior: 07](07-migra-tu-instalacion.md) · [Siguiente: 09 →](09-validacion-final.md)
