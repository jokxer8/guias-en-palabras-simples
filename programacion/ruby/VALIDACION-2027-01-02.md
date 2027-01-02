# Validación · Ruby 01–02 · 02/01/2027

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md)

## Evidencia y límite

Consulta documental del índice de GoalKicker y documentación oficial Ruby de instalación, IRB, asignación, Integer, Float, String y Kernel. El comando de inventario `ruby --version` devolvió «command not found»; IRB tampoco se encontró. No se instaló ninguna herramienta. No se ejecutó Ruby, IRB ni un servicio en línea. Los resultados que siguen son predicciones de diseño, no capturas de ejecución.

| Capítulo | Caso revisado | Predicción correcta | Defecto que debe detectarse |
|---|---|---|---|
| 01 | Original, inversión, comentario, restauración | Dos líneas en orden; inversión; una línea; dos originales | Si se imprime # fuera de comillas aparece una tercera línea no autorizada |
| 01 | Entrega #4 frente a comentario | Conserva #4, no imprime comentario | Eliminar # dentro de cadenas cambia el texto |
| 01 | Cambio de cartel guardado y fichero indicado | Puerta abierta permanece; revisión pasa a aprobada | Ejecutar archivo anterior conserva pendiente |
| 02 | 3 y 0 horas × 30 | 90 y 0 | Omitir segundo cálculo repite 90 |
| 02 | 3 y 0 horas × 45 | 135 y 0 | Importe fijo no cambia |
| 02 | 4, 1, 0 paquetes × 6 | 24, 6, 0 | Sumar arroja 10,7,6 |
| 02 | 7 y 8 metros / 2 frente a / 2.0 | 3,3.5,4,4.0 | Usar solo números enteros trunca 3.5 |
| 02 | A + 12 como cadenas; p(0); p(nil); 2,5 horas × 7 | A12, 0, nil, 14, 35 | Confundir ausencia con cero o no recalcular rompe el segundo estado/importe |

Los casos negativos de comilla no cerrada y suma Number/String se revisaron documentalmente; mensaje, estado de salida y restauración en intérprete siguen pendientes. Las seis prácticas se resolvieron por lectura y razonamiento de sus datos, con 24 pistas progresivas separadas. No demuestran ejecución ni aprendizaje real. La evaluación del módulo se incorporará cuando cierre 04.

Para acreditar ejecución, guarda los bloques literales en archivos separados con UTF-8, registra versión, comando y salida estándar/error, prueba original, variante y restauración en carpeta desechable. Verifica IRB separadamente, sin atribuirle la salida del archivo.

**Comprobación independiente del diseño:** 21/21 aserciones aritméticas y de concatenación de texto, incluyendo cuatro contrapruebas de fórmula incompleta, suma en lugar de multiplicación y división truncada. Se usó un modelo aritmético independiente en Python, no el intérprete Ruby: no verifica sintaxis, tipos, salida ni errores de Ruby. Los tres SVG se analizaron como XML y se renderizaron con Inkscape a 380 px de ancho; lectura visual local sin cortes ni solapamientos, vista GitHub real pendiente.
