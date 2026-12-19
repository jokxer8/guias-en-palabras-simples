# 14 · Prácticas difíciles: construye y comprueba un inventario

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

El **lote** es el grupo de movimientos que se acepta o rechaza completo. La copia temporal permite probarlos sin modificar el original; el archivo candidato guarda el resultado aparte. Imagina que el primer movimiento funciona y el segundo falla: anota cómo demostrarás que no se aplicó ninguno al original.

## ¿Por qué?
Una salida de stock no puede dejar cantidades negativas ni alterar la copia anterior de trabajo.

## ¿Para qué?
Aplica movimientos a una copia temporal en memoria. Si falla alguno, no publiques el resultado. Genera un archivo candidato distinto del original y comprueba su contenido antes de sustituir nada.

## ¿Cómo?

![Recorrido: Copiar el stock, Validar movimientos, Leer el candidato](../assets/14-recorrido.svg)

### Movimientos de inventario

Se parte de {7, 4}. Mover -3 en el primer producto y +2 en el segundo produce {4, 6}; mover -8 debe rechazar el lote entero.

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
Ejecuta en una carpeta desechable. El modo wx exige que el candidato no exista. No se instala como inventario definitivo ni se garantiza durabilidad ante un corte. Si una escritura falla, descarta el candidato incompleto después de inspeccionarlo.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/14-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/14-rectifica-tu-solucion.md)

[Anterior](13-practicas-intermedias-valida-y-organiza-registros.md) · [Volver a Programación](../../README.md)
