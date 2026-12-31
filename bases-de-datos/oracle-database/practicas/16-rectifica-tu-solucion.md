# 16 · Rectifica tu solución

[Regresa al enunciado](../capitulos/16-data-pump-y-recuperacion.md)

Expectativas razonadas; no son salidas de un motor.

## Fácil

Data Pump es apropiado para exportar/importar objetos y datos lógicos. Inventario de filas/metadatos, export con log, destino aparte, import y cotejo 1/0,2/5 y definiciones. Archivo existente no acredita importación; falta 2 implica rechazo. Reintento: dos IDs iguales a esperados pero cantidad del 1 cambia a 1, rechazo.

## Intermedia

Falta 11, sobra 12, PK ausente; no aceptar. Consulta IDs, cantidades y diccionario; preserva copia original para revisar proceso de importación, sin operar origen. Control coincide en datos y PK, acredita esas comprobaciones únicamente. Reintento: IDs 10,11 y valores correctos, PK ausente: todavía no aceptar.

## Difícil

Catálogo lógico: Data Pump. Pérdida física: estrategia de respaldo/recuperación física con RMAN y administrador, no basta el export. Cola requiere comprobar estado/consumo con herramientas y autorización propias; no asumir mensaje entregado. Reintento: pérdida de un catálogo aislado sin fallo físico, propuesta importación y cotejo en destino de prueba.

## Recuperación después del intervalo

- 24 h: No, falta 2, sobra 3.
- 7 días: Definición de tabla y restricción; no aprobar recuperación completa.
- 30 días: Plan físico RMAN con respaldo y recuperación autorizada; dump lógico solo complementa.

## Contraprueba de diseño

[Comprobaciones de datos y decisiones 15–16](verificar_15_16.py). Modelo documental con datos ficticios; no ejecuta el motor ni acredita recuperación real.
