# 13 · Pistas

[← Capítulo](../capitulos/13-practica-facil-organiza-el-catalogo.md)

El límite se escribe `precio <= 65.00`: <= incluye el límite. Une esta condición con la de existencia usando AND; luego ordena por precio e ID.

Intenta escribir primero tu decisión y el resultado esperado. [Rectifica tu solución](13-rectifica-tu-solucion.md).

## Repaso de toda la ruta

M1: DATABASE() ubica la sesión; DECIMAL evita convertir dinero en una aproximación, NULL indica ausencia. M2: relaciona por ID y conserva clientes desde la izquierda; usa un filtro inequívoco al corregir. M3: revisa las funciones del capítulo 07 y las consultas 08–09. M4: SHOW TABLES y SHOW GRANTS son lecturas; usa el procedimiento de respaldo probado en una base aislada.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

WHERE conserva filas que cumplen; ORDER BY precio,id desempata; COUNT(*) cuenta solo las filas filtradas.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Un producto sin existencias entra en el listado aunque sea barato? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista productos disponibles por precio e ID. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE existencia>0 y orden por precio,id. Completa solo los nombres y valores del caso.
- Intermedia: AND con precio máximo y COUNT. Comprueba que el primer caso sigue siendo válido.
- Difícil: Informes complementarios de existencia. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
