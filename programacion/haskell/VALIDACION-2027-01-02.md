# Validación de la tanda · 2 de enero de 2027

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md)

## Evidencia separada del intento

Los ejemplos se revisaron contra el manual de GHCi y la documentación de Haskell. No se encontró GHC, GHCi ni runghc en el entorno de preparación; no se descargaron ni instalaron herramientas. No se comprobó la ejecución del código Haskell, los diagnósticos, el Playground ni el comportamiento de estudiantes.

<details><summary>Resultados de razonamiento y contrastes (pueden revelar respuestas)</summary>

Se ejecutaron 21 comparaciones aritméticas independientes con Python 3 como modelo matemático, no como intérprete de Haskell. Se incluyeron expresiones de capítulo 01 y cantidades de 02; las fórmulas erróneas se compararon con resultados distintos de las reglas requeridas.

| Capacidad | Defecto plausible | Datos discriminantes / comparación |
|---|---|---|
| Sumar cantidades | No agregar las cajas nuevas | 6+5 / 6+7, 11 / 13 |
| Cambiar aviso | Ejecutar versión antigua sin recargar | Turno disponible / Turno ocupado; Fila A / Fila B, revisión documental, pendiente ejecutar GHCi |
| Definir multiplicación | Usar suma | Para 0 cajas: 0 frente a 4; para 3: 12 frente a 7 |
| Añadir reserva una sola vez | Multiplicar reserva | Fichas con 0 y 4: 2 y 14 frente a 0 y 20 |
| Agrupar operaciones y tipo | Sumar antes de multiplicar | Tornillos con 0 y 3: 1 y 16 frente a 5 y 20 |
| Respetar firma | Usar texto como entero | Tornillos con 3 frente a "3"; revisión documental, diagnóstico literal pendiente |

El contraste matemático no certifica comprobación estática de tipos, carga, impresión ni ejecución. Retomar los casos originales, defectuosos y restaurados en GHCi cuando exista un entorno autorizado.

</details>

Validación pedagógica pendiente; no se observó a estudiantes ni se midió autonomía. El módulo 1 aún no ha cerrado.

Control visual: portada y dos mapas SVG se analizaron como XML y se renderizaron con Inkscape a 380 px de ancho; revisión visual del montaje sin cortes ni texto superpuesto. La vista real de GitHub queda pendiente de publicación.
