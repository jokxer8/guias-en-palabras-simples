# Comprobaciones de C · 3.1 (27 diciembre 2026)

[Portada](README.md) · [Evaluaciones](EVALUACIONES-ACUMULATIVAS.md) · [Rectificación](practicas/evaluaciones-acumulativas-rectificacion.md)

Entorno aislado Linux, GCC 14.2.0 (Debian 14.2.0-19), C17. Se extrajeron literalmente los bloques Markdown señalados y se compilaron con `gcc -std=c17 -Wall -Wextra -Wpedantic -Werror fuente.c -o ensayo`. Las ejecuciones utilizaron carpetas temporales y archivos ficticios; no se usó un NAS ni otro equipo personal.

| Bloque exacto | Entrada o escenario | Resultado comprobado |
|---|---|---|
| [Módulo 1](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-1) | (2,5),(3,4),(0,8),(1,13) | Totales 10,12,0,13; 2,3,0,1 filas; solo 12 y 13 alcanzan límite |
| Mismo bloque, copia mutada | Cambiar `>=12` por `>12` | Se detectó clasificación incorrecta para 12 |
| Mismo bloque, copia mutada | Cambiar `i<=paquetes` por `i<paquetes` | Se detectó última fila ausente |
| [Capítulo 07](capitulos/07-lee-y-valida-texto-con-fgets.md) | A + salto; ABCDEFG + salto; ABCDEFG sin salto | Admitidos (estado 0) |
| Capítulo 07 | ABCDEFGH sin y con salto; línea vacía; EOF inmediato | Rechazados (estado distinto de cero) |
| [Capítulo 11](capitulos/11-lee-y-escribe-archivos-y-comprueba-errores.md) | Dos líneas; entrada vacía; 125 caracteres ASCII sin salto | Salida nueva igual byte por byte; éxito |
| Capítulo 11 | Entrada ausente | Falla sin crear copia |
| Capítulo 11 | Candidato preexistente CONSERVAR | Falla y contenido intacto |
| Capítulo 11, copia mutada | Cambiar `"wx"` por `"w"`, candidato preexistente CONSERVAR | Se observó pérdida de contenido, que el control detectó en carpeta desechable |

16 comprobaciones agrupadas de caso/variante (la primera agrupa cuatro entradas). Las variantes incorrectas se prepararon únicamente en una copia local temporal y no se incorporaron al código de ejemplo. La ejecución no equivale a comprobar cada reto nuevo; los módulos 2 y 3 completos, las variantes nuevas restantes y la validación con alumnos siguen pendientes.

**Cómo repetir:** copia cada bloque completo en una carpeta temporal distinta. Compila con la orden anterior. Para 07, pasa cada texto (con o sin salto indicado) por entrada estándar y comprueba `$?`. Para 11, crea o no `entrada.txt` y `copia.txt` según el caso, ejecuta allí y compara contenido. Conserva los archivos preexistentes de prueba; nunca reproduzcas el mutante w con material real.

## Modelos adicionales de rectificación

Se compilaron y ejecutaron también estos bloques completos nuevos (último bloque de la sección Difícil en cada archivo), con las mismas opciones de comprobación, sin errores ni avisos. Son los datos incorporados en la fuente; no se ejecutaron todas las mutaciones manuales sugeridas en cada modelo.

| Bloque | Salida comprobada |
|---|---|
| [01 · Rectificación](practicas/01-rectifica-tu-solucion.md) | Antes |
| [02 · Rectificación](practicas/02-rectifica-tu-solucion.md) | 30,18,0 |
| [03 · Rectificación](practicas/03-rectifica-tu-solucion.md) | Sin descuento para 39 |
| [04 · Rectificación](practicas/04-rectifica-tu-solucion.md) | 8 para 4 jornadas |
| [05 · Rectificación](practicas/05-rectifica-tu-solucion.md) | 23,15 |
| [06 · Rectificación](practicas/06-rectifica-tu-solucion.md) | parciales 1,3,6 |
| [08 · Rectificación](practicas/08-rectifica-tu-solucion.md) | Dentro 8; originales 5,8 |
| [10 · Rectificación](practicas/10-rectifica-tu-solucion.md) | 12 para n=3 |
| [12 · Rectificación](practicas/12-rectifica-tu-solucion.md) | 7, candidato nuevo |

Son 9 procesos adicionales correctos; las variantes no ensayadas permanecen pendientes.

## Contraprueba posterior · módulos 2 y 3

Se construyeron los modelos completos [módulo 2](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-2) y [módulo 3](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-3), no solo la respuesta textual. El [verificador](../../herramientas/verificar_contraprueba_31.py) extrae los archivos directamente de Markdown. En Linux, GCC 14.2.0 C17, 14 casos agrupados: etiqueta de 7 bytes con salto y EOF, un byte, 8 bytes, entrada vacía, EOF inmediato, ajuste al índice correcto y mutantes de índice/truncado; reserva/enlace, creación y relectura de total, segunda ejecución, destino preexistente, directorio y mutación w (solo carpeta ficticia). Cuatro controles negativos detectados. No se afirma que se probaran todas las nuevas variantes ni fallo de memoria física o apagón.
