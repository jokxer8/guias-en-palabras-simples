# Comprobaciones de comportamiento TypeScript · 3.1 (27 diciembre 2026)

[Portada](README.md) · [Evaluaciones](practicas/EVALUACIONES-ACUMULATIVAS.md) · [Rectificación](practicas/EVALUACIONES-RECTIFICACION.md)

Se ejecutaron literalmente bloques `typescript` de los documentos de rectificación en archivos .ts temporales mediante `node archivo.ts`, Node.js 24.24.0 Linux. Node elimina las anotaciones de tipo para ejecutar JavaScript; esto **no constituye compilación tsc, emisión comprobada de JavaScript ni comprobación estática**. Diagnósticos de casos inválidos con TypeScript, Playground y validación pedagógica permanecen pendientes.

| Bloque | Salida de comportamiento comprobada |
|---|---|
| [01](practicas/01-rectifica-tu-solucion.md), difícil | Recibido/Cerrado y orden invertido |
| [02](practicas/02-rectifica-tu-solucion.md), difícil | 18 10 28; 0 10 10 |
| [03](practicas/03-rectifica-tu-solucion.md), difícil | Norte 4 nuevo; 0 10; 2 12 |
| [04](practicas/04-rectifica-tu-solucion.md), difícil | 5,13,cerrado,Sin registro mediante cuatro inicializaciones |
| [05](practicas/05-rectifica-tu-solucion.md), difícil | 90 y 60 |
| [06](practicas/06-rectifica-tu-solucion.md), difícil | 5 0 0 |
| [07](practicas/07-rectifica-tu-solucion.md), difícil | 16 0; 16 24 |
| [08](practicas/08-rectifica-tu-solucion.md), difícil | B,A,7,3 |
| [Módulo 2](practicas/EVALUACIONES-RECTIFICACION.md#modulo-2) | 10,0,0,16,15,A,D,5,7 |
| Módulo 2, mutante sin regla confirmada | Caso C devuelve 16, control lo detectó |
| Módulo 2, mutante tarifa constante 2 | Tarifa alternativa deja de producir 15, control lo detectó |
| Módulo 2, mutante siempre reemplaza | Selector con false devuelve D, control lo detectó |

16 comprobaciones de comportamiento agrupadas (ocho retos difíciles, una inversión extra de 01, tres entradas adicionales de 04, un módulo y tres variantes incorrectas). Para repetir, copia un bloque por archivo; en 04 cambia solo la inicialización. Para los controles negativos crea otra copia y altera una condición a la vez. No confundas las salidas observadas con resultados de tsc. Las variantes incorrectas no se conservan como código recomendado.
