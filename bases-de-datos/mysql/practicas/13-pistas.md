# Pistas · 13 · Práctica fácil: organiza el catálogo

[Regresa al enunciado](../capitulos/13-practica-facil-organiza-el-catalogo.md) · [Rectifica después del intento](13-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Disponible significa stock positivo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué producto tiene existencia0?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra antes de ordenar por precio e ID

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE existencias ___ 0 ORDER BY precio,id

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Precio máximo incluye igualdad

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Pan y Agua comparten precio20?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Combina stock y precio, compara contador

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE existencias>0 AND precio <= ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Grupos complementarios

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ID representa Jugo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Coteja conteos agotados/disponibles y total

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Tres conteos: `WHERE existencias ___ 0`, `WHERE existencias ___ 0` y total sin filtro. Decide los operadores complementarios y comprueba la igualdad.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/13-practica-facil-organiza-el-catalogo.md)

El límite se escribe `precio <= 65.00`: <= incluye el límite. Une esta condición con la de existencia usando AND; luego ordena por precio e ID.

Intenta escribir primero tu decisión y el resultado esperado.

## Repaso de toda la ruta

M1: DATABASE() ubica la sesión; DECIMAL evita convertir dinero en una aproximación, NULL indica ausencia. M2: relaciona por ID y conserva clientes desde la izquierda; usa un filtro inequívoco al corregir. M3: revisa las funciones del capítulo 07 y las consultas 08–09. M4: SHOW TABLES y SHOW GRANTS son lecturas; usa el procedimiento de respaldo probado en una base aislada.

</details>
