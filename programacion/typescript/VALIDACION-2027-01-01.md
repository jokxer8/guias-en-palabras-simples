# Validación 3.2 · TypeScript · 01/01/2027

[Plan Maestro](PLAN-MAESTRO.md) · [Capítulo 17](capitulos/17-practicas-intermedias.md) · [Capítulo 18](capitulos/18-practicas-avanzadas.md)

**Alcance:** dos prácticas finales, seis retos, 24 pistas, rectificaciones y repasos individuales. No se crea un nuevo módulo; el módulo 4 ya se cerró en 15.

**Ejecución:** `python3 -B practicas/verificar_17_18.py` desde esta guía; Node v24.24.0, 21 procesos correctos. Seis procesos extraen literalmente los bloques del capítulo y contrastan original, mutación y restauración; 15 procesos adicionales verifican modelos de comportamiento, incluido un módulo local .ts y una dependencia .mjs ficticia en directorio temporal. Node elimina tipos, no comprueba estáticamente las anotaciones. La extensión del módulo de contraste responde a Node y no demuestra la configuración tsc de la guía. Los modelos no son pruebas de compilación.

| Caso | Contraste |
|---|---|
| Ficha | La mutación !dias trata cero como ausencia; la versión restaurada devuelve 0. |
| Genérico | Array con 0 o texto vacío no se confunde con array vacío. |
| Clase | Instancias de precios 4,7,9 preservan independientemente 12,21,27 para tres unidades. |
| Regla | El extremo 4 del ejemplo y el extremo 6 del reto detectan la exclusión indebida. |
| Dependencia | Factor 3→2 altera resultados de 2,5,4 sin cambiar firma; restaurado devuelve 6,15,12. |
| Informe | !cantidad borra cero, y >=5 rechaza cinco. Ambas mutaciones se contrastaron por separado; restauración conserva siete resultados y entrada. |

No existe tsc en PATH ni en las ubicaciones globales consultadas. No se instaló nada, no se creó Actions ni se tocaron otros repositorios. Compilación estricta, diagnósticos estáticos de 11–12 y 18, DOM y Playground permanecen pendientes. Tampoco se acredita aprendizaje individual.

**Consulta primaria:** [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html), [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html), [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html), [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html).
