# Verificación · MATLAB 11–12 · 29/12/2026

[Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Evaluación 3](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3)

**Evidencia técnica limitada:** Python 3, cálculos independientes de los modelos numéricos (no ejecución MATLAB ni Octave): 39 contrastes de resultados y tres contrastes negativos; duración irregular en integración, índice FFT vs Hz y tasa modificada. El verificador [local](practicas/verificar_11_12.py) reproduce aritmética racional, DFT directa de cuatro muestras y solución exacta de tasa constante. En el módulo los giros y sistemas se cotejaron por sustitución. La interpolación fuera de rango está descrita según el comportamiento documental de interp1 lineal, no por ejecución. Se consultó MathWorks sobre trapz, FFT y ode45; las salidas guiadas y respuestas de prácticas son cálculos previstos. No se ha comprobado el algoritmo adaptativo, los diagnósticos ni las gráficas en MATLAB. Repetir en entorno autorizado antes de afirmar ejecución.

**Diseño discriminante:** el caso interior distingue lectura de interpolación; los intervalos 0,2,5 frente a 0,1,5 distinguen integración con tiempos reales de separación unitaria. El máximo de una FFT indexada desde uno no coincide con su frecuencia en Hz. Dos tasas con el mismo estado inicial detectan un resultado congelado. El módulo contrasta signos de giro y dos sistemas, más ambas señales y tasas.

**Estado pedagógico:** 6 prácticas, 24 pistas y rectificaciones, 6 repasos individuales y cierre de módulo con tres repasos posteriores; revisión editorial, no prueba observada de aprendizaje. No hubo MATLAB disponible, instalación ni acceso a equipo del usuario.
