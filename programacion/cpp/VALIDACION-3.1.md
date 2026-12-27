# Comprobaciones de C++ · 3.1 (27 diciembre 2026)

[Portada](README.md) · [Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

Linux aislado, G++ 14.2.0 (Debian 14.2.0-19), C++17. Se extrajeron literalmente los bloques Markdown señalados y compilaron con `g++ -std=c++17 -Wall -Wextra -Wpedantic -Werror fuente.cpp -o ensayo`.

| Bloque exacto | Entrada o escenario | Resultado comprobado |
|---|---|---|
| [Módulo 1](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-1) | 0,2,3,4 sesiones | Totales por retorno y referencia coinciden: 0,30,45,60; solo 45 y 60 extensas |
| Mismo bloque, copia mutada | `>=45` pasa a `>45` | Caso 3 sesiones detecta clasificación falsa |
| Mismo bloque, copia mutada | Quitar & del parámetro de acumular | El total de la variable original queda en 0; se detectó discrepancia |
| [Capítulo 12, rectificación](practicas/12-rectifica-tu-solucion.md) | IDs 5,7,3; cantidades 4,2,4 | Orden 3,5,7, original 5,7,3 |
| Capítulo 12, copia mutada | Quitar desempate de ID, retornar false si cantidades iguales | Vista 5,3,7; el control detectó el error |
| [Capítulo 10](capitulos/10-lee-archivos-y-trata-errores.md) | Mar, línea vacía, Costa sin salto al final | Dos títulos y estado 0 |
| Capítulo 10 | Archivo de cero bytes | Lecturas: 0, éxito |
| Capítulo 10 | Ruta ausente | Estado 1 |
| Capítulo 10 | Sin argumento | Estado 2 |

9 comprobaciones agrupadas, la primera agrupa cuatro entradas. Las variantes deliberadamente incorrectas se probaron solo en copias temporales. Puedes repetir copiando los bloques completos, ejecutándolos y contrastando literalmente las salidas. Para el último ejemplo crea los archivos ficticios y pasa su ruta al ejecutable; no uses datos reales.

Los módulos 2 y 3 completos, otras prácticas nuevas, demás compiladores y la validación con estudiantes no se declaran comprobados.

## Modelos adicionales de rectificación

Se compilaron y ejecutaron también estos bloques completos nuevos (último bloque de la sección Difícil en cada archivo), con las mismas opciones de comprobación, sin errores ni avisos. Son los datos incorporados en la fuente; no se ejecutaron todas las mutaciones manuales sugeridas en cada modelo.

| Bloque | Salida comprobada |
|---|---|
| [01 · Rectificación](practicas/01-rectifica-tu-solucion.md) | Antes |
| [02 · Rectificación](practicas/02-rectifica-tu-solucion.md) | -2,0,1 |
| [03 · Rectificación](practicas/03-rectifica-tu-solucion.md) | 8, Alcanza |
| [04 · Rectificación](practicas/04-rectifica-tu-solucion.md) | 8; originales 5,8 |
| [05 · Rectificación](practicas/05-rectifica-tu-solucion.md) | 2 5; 3 6; 0 0 |
| [06 · Rectificación](practicas/06-rectifica-tu-solucion.md) | Encontrado; A B B C; C B A B |
| [07 · Rectificación](practicas/07-rectifica-tu-solucion.md) | 1,0,1,1 |
| [11 · Rectificación](practicas/11-rectifica-tu-solucion.md) | Ausente; Este Norte Sur; Sur Norte Este |

Son 8 procesos adicionales correctos; las variantes no ensayadas permanecen pendientes.

## Contraprueba posterior · módulos 2 y 3

Se añadieron modelos completos [módulo 2](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-2) y [módulo 3](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-3). El [verificador](../../herramientas/verificar_contraprueba_31.py) extrae los bloques Markdown, compila con G++ 14.2.0 C++17 y ejecuta en carpetas desechables Linux. 15 casos agrupados: presencia/ausencia, original y copia, préstamo y duplicados, tres mutantes; lectura de última línea y vacía, destino accesible preexistente, archivo ausente, directorio, enlace sin implementación, y mutaciones que cuentan vacías u ocultan ausencia. Seis controles negativos detectados. C++17 no tiene apertura exclusiva portable con ofstream; el modelo se limita a una carpeta nueva de laboratorio, no afirma protección contra colisiones concurrentes ni durabilidad física.
