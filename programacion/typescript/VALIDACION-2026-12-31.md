# Validación editorial y técnica · 31/12/2026

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [15](capitulos/15-depuracion-y-pruebas.md) · [16](capitulos/16-practicas-faciles.md)

- Revisión documental del comportamiento de [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html); una emisión impedida no elimina automáticamente los artefactos anteriores.
- `python3 -B practicas/verificar_15_16.py` en Python 3.12.16/Linux ejecutó 17 procesos Node.js 24.24.0 en un directorio temporal. Primer bloque literal 15: original, mutante de límite estricto (fallo esperado con mensaje máximo), restaurada; bloque literal 16: original, dato modificado, índice incorrecto, restaurado. Los otros diez procesos contrastan modelos de solución independiente y evaluación (límites, ausencia frente a cero, retorno, etiquetas y conservación de estado). El script elimina el directorio temporal al finalizar.
- Node ejecuta esos subconjuntos de TS eliminando tipos. **No constituye compilación estática, prueba en Playground, DOM real, decoradores ni tsc**. No se instaló compilador ni ejecutó un entorno externo. Los diagnósticos de tipo quedan pendientes.
- Seis actividades, 24 pistas individuales, cuatro del módulo, rectificaciones y repasos específicos. Módulo 4 cerrado editorialmente; sin evaluación real de estudiante.
