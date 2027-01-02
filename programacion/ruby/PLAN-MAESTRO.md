# Plan Maestro · Ruby desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**2 publicados · 20 pendientes.** No necesitas experiencia previa.

Recorrido editorial basado en los 69 temas del índice de [Ruby Notes for Professionals, GoalKicker, mayo de 2018](https://goalkicker.com/RubyBook/), recopilación de documentación de Stack Overflow, texto CC BY-SA según el editor. No reproduce texto ni gráficos; los ejemplos son originales y se contrastan con el [manual oficial](https://docs.ruby-lang.org/en/) y las [versiones mantenidas](https://www.ruby-lang.org/en/downloads/). Las herramientas de 2018 no constituyen una recomendación actual.

| Capítulo | Tema | Comprueba que puedes… | Estado | Referencia en el libro |
|---:|---|---|---|---|
| 01 | [Tu primer mensaje con Ruby](capitulos/01-entorno-y-primer-programa.md) | Distinguir IRB, archivo y salida; mostrar mensajes en orden | Publicado | 1, 8, 60, 69 |
| 02 | [Variables, números y texto](capitulos/02-variables-numeros-y-texto.md) | Asignar y recalcular; distinguir texto, número y nil | Publicado | 3, 11, 14 |
| 03 | Conversiones, símbolos, constantes y alcance | Convertir datos sin confundir cadenas; delimitar nombres | Pendiente | 2, 4, 6–7, 15 |
| 04 | Decisiones y bucles | Seleccionar regla y terminar repetición con casos límite | Pendiente | 17, 21, 54 |
| 05 | Arrays, rangos y hashes | Organizar posiciones y claves sin omitir valores | Pendiente | 9–10, 19, 34 |
| 06 | Métodos y parámetros | Definir resultados, argumentos, retorno y recursión | Pendiente | 18, 38–39, 53 |
| 07 | Bloques, iteradores y Enumerable | Transformar colecciones y conservar orden y datos | Pendiente | 20–24 |
| 08 | Proc, lambda y cierres | Separar reglas reutilizables de sus datos | Pendiente | 20 |
| 09 | Clases, instancias y self | Modelar estado independiente y mensajes | Pendiente | 25, 45, 48, 52, 55 |
| 10 | Encapsulación y visibilidad | Proteger reglas de estado mediante interfaz | Pendiente | 30–31 |
| 11 | Módulos, mixins y composición | Comparar colaboración, reutilización y herencia | Pendiente | 16, 26, 35 |
| 12 | Excepciones y recuperación | Distinguir begin, rescue y ensure; evitar ocultar fallos | Pendiente | 22, 58 |
| 13 | Archivos y expresiones regulares | Leer y validar texto local de prueba | Pendiente | 28–29 |
| 14 | Fechas, JSON y formatos | Representar tiempos y convertir datos completos | Pendiente | 12–13, 40 |
| 15 | Gemas, versiones y dependencias | Reconocer Bundler, require, variables de entorno y versiones sin secretos | Pendiente | 5, 32, 42–44, 68 |
| 16 | Pruebas y depuración | Diseñar casos negativos y diagnosticar errores | Pendiente | 41, 67 |
| 17 | Aplicaciones de terminal | Interpretar opciones y argumentos sin shell inseguro | Pendiente | 59, 64–65 |
| 18 | Hilos, colas e introspección | Separar coordinación y exploración del estado | Pendiente | 33, 36, 46–47, 56, 62 |
| 19 | Panorama avanzado y límites | Reconocer ERB, metaprogramación, refinamientos, Hanami y extensiones C; evitar eval inseguro | Pendiente | 27, 37, 49–51, 57, 61, 63, 66 |
| 20 | Prácticas fáciles | Resolver problemas pequeños sin copiar | Pendiente | Síntesis 01–07 |
| 21 | Prácticas intermedias | Combinar datos, métodos, clases y archivos | Pendiente | Síntesis 08–14 |
| 22 | Prácticas avanzadas | Construir, comprobar y documentar una aplicación local | Pendiente | Síntesis 15–19 |

## Alcance
Los temas 27, 37, 49–51, 57, 61, 63, 65, 66 y 68 son profundización o panorama según versión mantenida: evaluación dinámica, modificación global de clases, integración con shell, dependencias web y extensiones nativas conllevan riesgos y preparación adicional. No se ejecutarán entradas no confiables ni se implementarán servicios externos. El capítulo 19 explica límites, alternativas y cómo estudiar esas herramientas por separado. Hanami no es Ruby básico ni Rails. No es una cobertura exhaustiva de cada tema del libro.

## Módulos y evaluación acumulativa 3.2

| Tramo | Capacidad a demostrar al cierre | Estado |
|---|---|---|
| 01–04 | Representar datos y elegir/repetir reglas con casos límite | En curso; evaluación prevista al cerrar 04 |
| 05–08 | Procesar colecciones con funciones y bloques | Pendiente |
| 09–12 | Diseñar objetos con reglas de estado y control de fallos | Pendiente |
| 13–16 | Procesar archivos, datos, dependencias y pruebas | Pendiente |
| 17–19 | Probar CLI y explicar límites de concurrencia/extensibilidad | Pendiente |
| 20–22 | Resolver tres encargos finales de dificultad creciente | Pendiente |

[Matriz de conocimientos](MATRIZ-CONOCIMIENTOS.md) · [Rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Estándar vigente](../../docs/educacion/ESTANDAR-EDITORIAL.md). Evaluaciones y recuperación acumulativa se abrirán tras cada cierre; los repasos individuales ya están disponibles.

## Registro de validación

[01–02 · 02/01/2027](VALIDACION-2027-01-02.md): revisión documental y comprobación de diseño, ejecución del intérprete pendiente. No se acreditan resultados de aprendizaje ni competencia profesional. Las tres prácticas finales tendrán pistas y rectificaciones separadas.
