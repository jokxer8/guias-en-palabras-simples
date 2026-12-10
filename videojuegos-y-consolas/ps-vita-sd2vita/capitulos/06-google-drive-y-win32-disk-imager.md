# 06 · Win32 Disk Imager no abre: revisa Google Drive

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** Solo si falla Win32 Disk Imager: basta comprobar si vuelve a abrir, sin escribir la tarjeta. Consulta: [05](05-prepara-microsd-en-windows.md).

![Falla al abrir → Salir de Drive → Reabrir y observar](../assets/06-google-drive-y-win32-disk-imager.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Una aplicación que ni siquiera arranca no se arregla formateando la tarjeta.
- **¿Para qué?** Aislar el fallo de arranque sin volver a borrar la tarjeta.
- **¿Cómo?** Reabre el programa con Drive cerrado y comprueba si aparece la tarjeta.
- **¿Cuándo usarlo?** Cuando el programa falla antes de escribir o ni siquiera abre.

## El hallazgo que evitó repetir el formato

**Caso reportado por el propietario:** Win32 Disk Imager no funcionaba con Google Drive para escritorio abierto. Después de salir de Drive, el programa volvió a abrir. Repetir el formateo no resolvía ese fallo de arranque.

**Evidencia externa:** el [ticket #85 de Win32 Disk Imager](https://sourceforge.net/p/win32diskimager/tickets/85/) se abrió el 18 de julio de 2020. Su autor informó que la versión 1.0 arrancaba al desconectar Google File Stream y otros usuarios describieron resultados semejantes. El ticket sigue abierto en la revisión consultada. [Google confirma que la transmisión monta una unidad virtual](https://support.google.com/drive/answer/13401938). La interferencia durante la detección de unidades es una explicación posible, no un diagnóstico demostrado para todos los equipos.

## Prueba reversible

1. Deja que termine la sincronización de archivos en uso. Abre el icono de **Google Drive** en el área de notificaciones de Windows y elige **Salir** desde el menú de configuración. Cerrar una pestaña del navegador no cierra Drive para escritorio.
2. Comprueba que el icono desaparezca y, si usabas transmisión, que ya no se vea la unidad de Drive. Cierra también cualquier ventana previa de Win32 Disk Imager.
3. Inicia de nuevo Win32 Disk Imager. Primero verifica que abra. Después comprueba si reconoce la microSD por letra y capacidad. No hace falta pulsar **Write** para verificar el arranque.
4. Si sigue fallando, revisa el lector, la letra de la unidad y los permisos. Si el programa abre, pero no puede escribir, comprueba que la imagen esté en una ruta local y que el lector no esté protegido contra escritura. No instales ejecutables modificados sugeridos en comentarios.

Puedes volver a abrir Drive al terminar. No hace falta desinstalarlo para probar esta hipótesis.

## Si abre pero falla al leer: Error 21

En una lectura del proyecto, Win32 Disk Imager alcanzó aproximadamente el 93 % y mostró «El dispositivo no está listo». No se confirmó la causa. Puede ser un lector inestable, una desconexión o un fallo de lectura. No es lo mismo que el fallo al abrir, y tampoco equivale a un error de escritura. No uses una imagen parcial para restaurar. Consulta [cómo comprobar una lectura completa](25-imagen-y-respaldo-nas.md).

## Comprueba que lo entendiste

Reabre el programa con Drive cerrado y comprueba si aparece la tarjeta. Si algo no coincide, anota el punto exacto antes de pasar al siguiente paso.

**Vuelve a la práctica:** si el programa ya abre y estás usando el método de Windows, vuelve a [preparar la nueva](05-prepara-microsd-en-windows.md#ruta-de-windows-con-win32-disk-imager). Si no abre, conserva la original y no repitas el formateo.

**Lectura por número:** [← Anterior: 05](05-prepara-microsd-en-windows.md) · [Siguiente: 07 →](07-migra-tu-instalacion.md)
