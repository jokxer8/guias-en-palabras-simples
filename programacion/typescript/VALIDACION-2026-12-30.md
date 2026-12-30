# Registro de comprobación · TypeScript 13–14

Fecha: 30/12/2026. Estándar 3.2. Módulo 4 abierto; cierre previsto en 15.

| Evidencia | Resultado | Límite |
|---|---|---|
| Cap. 13: código TypeScript literal y variantes, con DOM simulado en Node 24.24.0 | 15 procesos correctos, incluidos id inexistente, cero visible, mutante de suma y restauración | El objeto document fue simulado; no acredita navegador real, empaquetador ni compilación estática |
| Cap. 14: clases, mixin literal, etiqueta fija errónea, restauración y cambios | 8 procesos correctos en Node 24.24.0 con eliminación de tipos | El bloque opcional con @ se revisó documentalmente; no se compiló ni ejecutó |
| Cap. 14: contraste de salida del método base con duplicación hipotética | 4 contrastes aritméticos correctos mediante Python | Modelo conceptual, no decorador ejecutado |
| Material | 6 retos, 24 pistas progresivas, 6 rectificaciones y repasos 24 h/7 d/30 d | Aprendizaje real pendiente |
| Gráficos | Dos SVG originales renderizados en Inkscape a 380 px y examinados | No representan ejecución de navegador |

Para la compilación y DOM se documentaron los límites de la comprobación: una referencia a un id de HTML inexistente no se comprueba con el sistema de tipos. El comportamiento comprobado empleó un objeto mínimo simulado que solo devuelve un elemento si coincide su id. La clase ampliada conservó los datos por instancia; sustituir el cálculo de la etiqueta por un texto fijo falló en el caso cero y el código original se recuperó.

Fuentes: [opciones](https://www.typescriptlang.org/docs/handbook/modules/guides/choosing-compiler-options.html), [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html), [mixins](https://www.typescriptlang.org/docs/handbook/mixins.html), [decoradores desde TypeScript 5](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#decorators) y [decoradores históricos](https://www.typescriptlang.org/docs/handbook/decorators.html).

No estaba disponible tsc. Node ejecuta la parte compatible mediante supresión de tipos; no diagnostica incompatibilidad estática, y no se certifican ni compilación con tsc ni ejecución de decoradores o browser. Pendientes de ambiente real y aprendizaje con estudiantes. No se instalaron dependencias.
