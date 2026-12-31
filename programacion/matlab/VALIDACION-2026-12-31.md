# Validación editorial y técnica · 31/12/2026

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [15](capitulos/15-diagnostico-rendimiento-y-buenas-practicas.md) · [16](capitulos/16-practicas-faciles.md)

- Revisión documental del contrato de [assert](https://www.mathworks.com/help/matlab/ref/assert.html) y [timeit](https://www.mathworks.com/help/matlab/ref/timeit.html), documentación R2026b. El tiempo se mide únicamente en un entorno real con funciones equivalentes.
- Se ejecutó `python3 -B practicas/verificar_15_16.py` desde la ruta de la guía, Python 3.12.16/Linux. **27 aserciones aritméticas independientes** (23 sentencias assert, dos en un ciclo de tres casos): frontera, igualdad estricta versus inclusiva, comparación por posición, cambio de una celda, recuento, totales por etiqueta, estado y frontera de módulo. El mutante >8 produce 0 precisamente en 8, y la corrección restaura 10; >14 falla en la frontera del módulo. No ejecuta archivos .m.
- MATLAB y Octave no utilizados: resultados .m, diagnósticos y tiempos pendientes, no acreditados por el contraste numérico. No se instalaron herramientas.
- Seis actividades, 24 pistas individuales, cuatro del módulo, rectificaciones y repasos específicos. El cierre editorial de módulo 4 y la práctica fácil no prueban competencia de un estudiante.
