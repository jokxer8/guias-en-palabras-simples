# 12 · Rectifica tu solución

[Capítulo](../capitulos/12-diagnostica-errores-y-prueba-reglas.md) · [Pistas](12-pistas.md)

Modelos de razonamiento; consulta tras intentar. No certifican ejecución.

<details>
<summary>Fácil · Detecta frontera</summary>

2→1, 8→2, 10→excepción. Mutante falla 8. Corrige a > y prueba 7→2, 9 excepción.

</details>

<details>
<summary>Intermedia · Detecta división incorrecta</summary>

4→1 en ambas; 6→1 mal, 2 correcto; restaurar +3. Reintento 1→1 y no 0.

</details>

<details>
<summary>Difícil · No escondas errores</summary>

0 debe lanzar; 5→2. No devolver 0 desde Cajas para error, deja lanzar y captura en Prueba. La variante que devuelve 0 falla al comparar -1. Reintenta 9 excepción y 6→2.

</details>

Registra autonomía y reintenta con los nuevos datos.
