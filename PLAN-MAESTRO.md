# Plan Maestro · En palabras simples

[← Catálogo](README.md)

La colección está pensada para quien nunca abrió un repositorio ni usó Linux. No tienes que completar una serie para empezar otra: cada una explica su punto de partida y cómo saber si estás listo para avanzar.

## Elige por dónde empezar

| Serie | Publicados | Primer ejercicio | Recorrido y comprobaciones |
|---|---:|---|---|
| Git desde cero | 4 | [Guarda tu primer cambio](git/capitulos/01-primer-historial-local.md) | [Plan Maestro de Git](git/PLAN-MAESTRO.md) |
| GitHub desde cero | 20 | [Crea tu repositorio con un README](github/capitulos/01-repositorio-y-readme.md) | [Plan Maestro de GitHub](github/PLAN-MAESTRO.md) |
| Linux de 0 a profesional | 12 | [Distingue núcleo, distribución y escritorio](linux/capitulos/01-que-es-linux.md) | [Plan Maestro de Linux](linux/PLAN-MAESTRO.md) |
| Bash desde cero | 4 | [Ejecuta tu primer comando](bash/capitulos/01-que-es-bash.md) | [Plan Maestro de Bash](bash/PLAN-MAESTRO.md) |
| PlayStation Vita de cero a multiconsola | 26 | [Identifica modelo, firmware y estado](ps-vita-sd2vita/capitulos/12-antes-de-cambiar-la-consola.md) | [Plan Maestro de PS Vita](ps-vita-sd2vita/PLAN-MAESTRO.md) |

```mermaid
flowchart LR
  A["Entiende el concepto"] --> B["Prepara lo necesario"]
  B --> C["Practica con un ejemplo"]
  C --> D{"¿Puedes comprobarlo?"}
  D -->|Sí| E["Avanza al siguiente capítulo"]
  D -->|Todavía no| F["Vuelve al requisito o practica en lectura"]
  F --> B
```

## Cómo se decide qué publicar

1. **Empieza por el resultado.** Define qué debe poder hacer o explicar el lector, no solo qué término leerá.
2. **Ordena los requisitos.** Enlaza el capítulo exacto que los enseña. Define cada término nuevo antes de usarlo y no conviertas una práctica opcional en requisito sin señalarlo.
3. **Enseña y practica.** Cada tema responde **¿Por qué?**, **¿Para qué?**, **¿Cómo?** y **¿Cuándo usarlo?** Incluye un ejemplo y un apoyo visual con texto alternativo. Una maqueta va rotulada como tal.
4. **Cierra con una comprobación.** Indica qué resultado esperar, qué hacer si no coincide y cómo avanzar. Separa lectura, práctica ejecutada y resultado confirmado. Nunca presentes una lectura de la guía como una prueba real.
5. **Publica en secuencia.** Si falta un concepto indispensable, publica ese puente primero. El plan de cada serie dice qué está disponible y qué está previsto; la cadencia no sustituye la preparación.

## Lista de revisión antes de publicar

- La persona puede entrar desde el catálogo, abrir el capítulo 01 y pasar al anterior o siguiente sin volver a buscar el índice. El capítulo numerado tiene una sola ubicación en `capitulos/`.
- Las rutas, anclajes, imágenes y fuentes necesarias están comprobados. Al cambiar una ruta, se actualizan los índices y los capítulos que enlazan a ella.
- Se distinguen las acciones de lectura de las que cambian archivos, permisos o dispositivos. Las prácticas que pueden borrar datos incluyen un punto explícito para detenerse.
- Si se hace una prueba con un lector nuevo, se anota dónde se detuvo y qué logró sin ayuda. Si solo se hizo auditoría documental, se registra como tal.

## Revisión del recorrido

En la revisión anterior se revisaron los 35 capítulos que estaban publicados, los planes por serie y la conexión entre las prácticas. Se aclaró, entre otros puntos, cuándo cerrar el primer issue, que el USB de Linux se prepara después de verificar la ISO y que la PS Vita debe tener un respaldo antes de preparar la tarjeta nueva. Con los capítulos nuevos de GitHub y Linux, la colección sumaba 54 capítulos antes de abrir Git y Bash; la siguiente revisión arrancó con 58 y esta tanda llevó el catálogo a 66. La tanda completó el proyecto integrador de GitHub, añadió una práctica de restauración y otra de red a Linux, y amplió Git y Bash a cuatro capítulos cada uno. El plan de Vita enlaza las cuatro etapas sin mover los capítulos de migración. Queda pendiente una prueba con lectores principiantes; la revisión documental no mide ese resultado.
