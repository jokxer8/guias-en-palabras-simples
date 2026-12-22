# 13 · Pistas

[← Capítulo](../capitulos/13-practica-facil-organiza-el-catalogo.md)

El límite se escribe `precio <= 65.00`: <= incluye el límite. Une esta condición con la de existencia usando AND; luego ordena por precio e ID.

Intenta escribir primero tu decisión y el resultado esperado. [Rectifica tu solución](13-rectifica-tu-solucion.md).

## Repaso de toda la ruta

M1: DATABASE() ubica la sesión; DECIMAL evita convertir dinero en una aproximación, NULL indica ausencia. M2: relaciona por ID y conserva clientes desde la izquierda; usa un filtro inequívoco al corregir. M3: revisa las funciones del capítulo 07 y las consultas 08–09. M4: SHOW TABLES y SHOW GRANTS son lecturas; usa el procedimiento de respaldo probado en una base aislada.
