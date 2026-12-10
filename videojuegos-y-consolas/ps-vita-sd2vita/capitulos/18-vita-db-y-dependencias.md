# 18 · VitaDB y dependencias: instala solo lo necesario

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** Consola preparada; comprueba Wi-Fi, espacio y que VitaShell abre. Puedes omitir este capítulo si no vas a usar el catálogo ni necesitas sus dependencias.

![Mensaje → Requisito → Verificación](../assets/18-vita-db-y-dependencias.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Una aplicación puede requerir una biblioteca y no por eso necesitar un nuevo plugin permanente.

**¿Para qué?** Separar actualización de una aplicación, requisito obligatorio y comodidad opcional.

**¿Cómo?** Revisa el mensaje, identifica el componente y sigue la documentación del autor para tu versión.

**¿Cuándo usarlo?** Cuando una herramienta pide un requisito o no abre por primera vez.

## En la práctica

1. [VitaDB Downloader](https://github.com/Rinnegatamante/VitaDB-Downloader) es un catálogo de aplicaciones homebrew. Comprueba procedencia y versión del VPK antes de instalarlo como en el [capítulo 13](13-apps-y-carpetas.md). La conexión Wi-Fi de la Vita permite usar el catálogo; la preparación con lector no hace que todo el proceso sea offline.
2. Si al abrir pide un componente, copia primero el mensaje exacto. El entorno PSM y el compilador gráfico que varias aplicaciones usan son dependencias distintas; [ShaRKF00D](https://github.com/OsirizX/ShaRKF00D) se relaciona con la preparación de ese compilador. No uses archivos de sistema de procedencia desconocida ni copies bibliotecas a ciegas.
3. Si aparece la oferta de un plugin de actualización periódica, puedes posponerla. En nuestro equipo se rechazó esa opción, ya que no hacía falta para probar los programas.
4. Comprueba que el catálogo abre y carga su lista. Si no aparece, revisa conexión y hora del sistema antes de cambiar firmware, plugins o montajes.

**Práctica:** elige una aplicación homebrew legítima, anota autor, versión y dependencia si existe, e identifica qué cambió al volver a abrirla.

[← Capítulo 17](17-sega-mega-drive.md) · [Capítulo 19 →](19-nintendo-64-daedalusx64.md)
