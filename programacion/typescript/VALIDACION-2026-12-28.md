# Validación técnica · capítulos 09–10

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md)

28 de diciembre de 2026. Entorno Linux aislado, Node.js v24.24.0. Se cotejó sintaxis con la documentación oficial de enumeraciones, estrechamiento y módulos. No se instaló TypeScript ni se utilizó Playground. No había tsc disponible.

La [prueba reproducible](practicas/verificar_09_10.py) extrae código de los capítulos y rectificaciones y crea archivos temporales. Ejecutar desde la raíz con `python3 programacion/typescript/practicas/verificar_09_10.py`; requiere Node con soporte experimental de transformación de enums, no agrega dependencias. El código de evidencia revela resultados; abrir después del intento.

| Capítulo | Contraprueba | Resultado |
|---|---|---|
| 09 | Cuatro bloques TS literales en archivos .ts con transformación experimental de tipos; variante incorrecta y restauración por bloque | 12 ejecuciones, 4 mutantes detectados. Comportamiento solamente, no chequeo estático. |
| 10 | Cinco grupos de módulos traducidos para la prueba a JavaScript CommonJS; variante incorrecta y restauración por grupo | 15 grupos (27 procesos individuales), cinco mutantes detectados. No es salida real de tsc. |

La variante del capítulo 09 confunde estado recibido con entregado, otra cambia rojo por amarillo, otra cambia bajo por medio y otra omite pausa. Los datos distinguen las cinco opciones relevantes, incluida ausencia. En 10 se altera una fórmula, se conserva una regla duplicada, se descarta signo, se pierde una tarifa y se cambia el nombre importado: ambos consumidores y datos diferentes impiden dar por bueno un resultado casual. El verificador compara salidas de la versión original, comprueba que el mutante diverge, restaura y vuelve a probar.

Compilación, diagnósticos estáticos, JavaScript efectivamente emitido por tsc y Playground pendientes. Ningún resultado de observación con alumnos ni competencia individual se ha registrado.
