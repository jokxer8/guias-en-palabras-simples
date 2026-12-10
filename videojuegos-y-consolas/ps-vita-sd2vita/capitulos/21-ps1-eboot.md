# 21 · PlayStation 1: identifica EBOOT.PBP y los datos dañados

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** XMB funcionando en [Adrenaline](20-psp-adrenaline.md) y una prueba PS1 con derechos de uso.

![Ruta → Icono → Partida](../assets/21-ps1-eboot.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Tener icono en la lista no garantiza que el archivo esté completo.

**¿Para qué?** Evitar borrar juegos funcionales por un fallo individual.

**¿Cómo?** Comprueba el árbol, después el arranque y al final la partida.

**¿Cuándo usarlo?** Si PS1 aparece como datos dañados o se congela en la primera pantalla.

## En la práctica

~~~text
ux0:pspemu/PSP/GAME/
└── NombreJuego/
    └── EBOOT.PBP
~~~

1. Comprueba el nombre del archivo y que no haya dos niveles de carpeta con el mismo nombre. Muestra las extensiones en Windows para detectar un nombre como `EBOOT.PBP.pbp`. Si el archivo está incompleto, extrae el candidato del conjunto de pruebas sin borrar los que funcionan.
2. Abre el juego en el XMB, espera a que pase de la portada y realiza una acción de juego. Si puedes, guarda y vuelve a cargar. Un icono, una miniatura o un menú no sustituyen esa comprobación.
3. Registra por separado: **datos dañados**, **abre y se queda en la primera pantalla** o **jugable en la prueba**. Si falla un archivo y funciona otro con el mismo entorno, revisa el archivo y su compatibilidad antes de tocar Adrenaline.

**Observado:** Kelvin conservó cuatro títulos PS1 probados y retiró los que aparecían dañados o se quedaban en la primera pantalla. No se verificó la causa de cada fallo ni se incluyen métodos de obtención de juegos.

[← Capítulo 20](20-psp-adrenaline.md) · [Capítulo 22 →](22-paquetes-licencias.md)
