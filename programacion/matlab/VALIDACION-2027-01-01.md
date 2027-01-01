# Validación 3.2 · MATLAB · 01/01/2027

[Plan Maestro](PLAN-MAESTRO.md) · [Capítulo 17](capitulos/17-practicas-intermedias.md) · [Capítulo 18](capitulos/18-practicas-avanzadas.md)

**Alcance:** publicación editorial de las dos prácticas finales, seis retos independientes, 24 pistas y rectificaciones. Los cuatro módulos ya estaban cerrados; no se crea otro cierre de módulo ni se reinician sus repasos.

**Evidencia técnica parcial:** `python3 -B practicas/verificar_17_18.py` desde esta guía: 34 aserciones aritméticas independientes, todas correctas. No hay ejecutable MATLAB disponible; no es una ejecución de MATLAB, ni de gráficas, ni de CSV importado ni una medición de rendimiento. Cotejo documental y cálculo independiente. No se instaló software.

| Caso | Contraste |
|---|---|
| Selección | [1 4 2 0 5] conserva 4 y 2; >2 pierde 2. |
| Trapecios | Las áreas de [1 5 1] coinciden con dos arreglos temporales; [1 5 3] distingue 15 de 14. Sin tiempos, los pasos son unitarios. |
| Grupos | Agregar B,0 mantiene suma pero incrementa conteo; descartar cero altera promedio. |
| Residuo | -3 viola tolerancia de 2 aunque la comparación sin abs lo acepte. |
| Sistema | [2;2] acierta segunda fila y falla primera; ambas deben verificarse. |
| Informe | Máximo 5 no alerta con >5; prueba con 4,5,6 y reconstruye áreas. |

**Consulta primaria:** [trapz](https://www.mathworks.com/help/matlab/ref/trapz.html), [indexación](https://www.mathworks.com/help/matlab/math/array-indexing.html), [mldivide](https://www.mathworks.com/help/matlab/ref/mldivide.html), [readtable](https://www.mathworks.com/help/matlab/ref/readtable.html). No es evidencia de aprendizaje con personas. Ejecución real del entorno, gráfica y pruebas de estudiantes siguen pendientes aun cuando el recorrido esté completo.
