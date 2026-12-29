# Verificación · TypeScript 11–12 · 29/12/2026

[Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Evaluación 3](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3)

**Ejecución real parcial:** Node.js 24.24.0 en Linux, 6 procesos separados con los bloques de programa exactos de los capítulos, extraídos por [verificador](practicas/verificar_11_12.py) en carpeta temporal. Capítulo 11: salida original 0/sin dato/10; mutante !n falla para cero; código restaurado reproduce original. Capítulo 12: carga la dependencia JavaScript literal desde el consumidor TypeScript, 0/15; mutante del factor da 0/12; restauración 0/15. Dos configuraciones JSON se analizaron como JSON y se comprobó presencia de strict y noEmitOnError. Node elimina o transforma tipos con --experimental-transform-types: **no ejecuta tsc, no chequea tipos ni interpreta tsconfig**. No se probó compilación estática, diagnóstico, emisión o salida compilada. Referencias oficiales TypeScript sobre tsconfig, strict, noEmitOnError y declaraciones cotejadas. Todas las pruebas de tsc permanecen pendientes; no se instalaron SDK ni paquetes.

**Diseño discriminante:** los 3 valores de una unión detectan pérdida de cero; una asignación de texto debe ser rechazada por el compilador, no inferimos eso de una ejecución sin tipos. Una declaración no verifica la implementación JavaScript: alterar la fórmula manteniendo el contrato demuestra por qué se necesita prueba dinámica. Evaluación con cero, null, cerrado y tarifa fija, incluyendo null cerrado para distinguir prioridad de decisión.

**Estado pedagógico:** 6 prácticas, 24 pistas y rectificaciones, repasos individuales y cierre acumulativo con rúbrica. Validación con estudiantes pendiente.
