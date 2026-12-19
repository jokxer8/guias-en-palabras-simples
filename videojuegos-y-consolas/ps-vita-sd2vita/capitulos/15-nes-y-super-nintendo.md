# 15 · NES y Super Nintendo: prueba una consola a la vez

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

NES y Super Nintendo pertenecen a la misma marca, pero son máquinas distintas. En RetroArch, el **núcleo** es el motor que interpreta el archivo para una de ellas. La **extensión**, como `.nes`, es el final del nombre y sirve como pista; renombrarla no convierte el contenido. Antes de probar, relaciona la plataforma de tu muestra autorizada con el motor previsto.

**Antes de empezar:** Completa la [primera prueba de RetroArch](14-retroarch-primera-prueba.md). Usa un archivo autorizado por plataforma.

![Plataforma → Núcleo → Tres pruebas](../assets/15-nes-y-super-nintendo.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Dos archivos de Nintendo no son necesariamente para la misma máquina.

**¿Para qué?** Asociar una extensión y una biblioteca a su núcleo sin adivinar.

**¿Cómo?** Carga FCEUmm o Snes9x 2005 y registra imagen, sonido y controles.

**¿Cuándo usarlo?** Al incorporar las primeras consolas clásicas.

## En la práctica

| Sistema | Núcleo del caso | Carpeta elegida | Ejemplo de extensión |
|---|---|---|---|
| NES | [FCEUmm](https://docs.libretro.com/library/fceumm/) | `ux0:roms/nes/` | `.nes` |
| Super Nintendo | [Snes9x 2005](https://docs.libretro.com/library/snes9x_2005/) | `ux0:roms/snes/` | `.sfc`, `.smc` |

1. Prueba primero NES: selecciona FCEUmm, abre un archivo de la carpeta NES y registra si ves imagen, oyes sonido y puedes avanzar desde el menú. Cierra el contenido.
2. Repite con Snes9x 2005 y un archivo de Super Nintendo. Los nombres de las carpetas los elegimos nosotros, no son requisitos del núcleo. No cambies una extensión para intentar convertir un juego.
3. Si el audio va entrecortado, vuelve a los valores predeterminados, desactiva un filtro que hayas activado y compara antes y después. No des por comprobado el resto del catálogo.

**Resultado reportado en la Vita del caso:** NES con imagen, sonido y controles; Super Nintendo funcional en la prueba. **Tu comprobación:** una fila separada por sistema y por archivo de prueba.

### Práctica de lectura

Una muestra autorizada de NES pasó imagen, sonido y controles. La de Super Nintendo todavía no se abrió. Escribe dos filas de registro: una con las tres comprobaciones y otra con «pendiente». Explica por qué los resultados de la primera no se pueden copiar a la segunda.

[← Capítulo 14](14-retroarch-primera-prueba.md) · [Capítulo 16 →](16-game-boy-gbc-gba.md)
