# Registro de comprobación · MATLAB 13–14

Fecha: 30/12/2026. Estándar 3.2. Módulo 4 abierto; cierre previsto en 15.

| Evidencia | Resultado | Límite |
|---|---|---|
| Cap. 13: lectura CSV en archivo temporal, agrupaciones, conteos, ceros, cambios y medias ponderadas | 16 contrastes correctos mediante Python; se comparó acumulación por etiqueta con los valores previstos | No es ejecución de MATLAB ni de readtable/groupsummary |
| Cap. 14: estados independientes, retorno asignado y descartado, total y nuevas entradas | 12 contrastes correctos mediante modelo de tuplas inmutables en Python | No acredita classdef ni sintaxis MATLAB |
| Material | 6 retos, 24 pistas progresivas, 6 rectificaciones con reintento y repasos 24 h/7 d/30 d | Aprendizaje con estudiantes no medido |
| Gráficos | Dos SVG originales renderizados en Inkscape a 380 px de ancho y examinados | No representan resultados del programa |

Se verificó que cambiar una fila a cero conserva conteo, que promediar medias de grupos de tamaños distintos puede producir 4,5 en vez de 4, y que descartar el retorno deja intacto el estado del objeto en el modelo. Se recuperaron los casos originales. Referencias: documentación oficial de [readtable](https://www.mathworks.com/help/matlab/ref/readtable.html), [groupsummary](https://www.mathworks.com/help/matlab/ref/double.groupsummary.html), [classdef](https://www.mathworks.com/help/matlab/ref/classdef.html) y [clases de valor](https://www.mathworks.com/help/matlab/matlab_oop/value-classes.html).

MATLAB y Octave no disponibles en el entorno aislado. Pendientes: ejecutar los bloques literales, verificar salida de tablas y actualización de clase en MATLAB, y comprobar comprensión con estudiantes reales. No se instalaron herramientas ni se conectaron equipos externos.
