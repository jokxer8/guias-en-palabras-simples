# 01 · Rectifica tu solución

[Capítulo](../capitulos/01-distingue-entidad-contexto-y-orm.md) · [Pistas](01-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Clave</summary>

Dos entidades, Id 1 y 2, Titulo Atlas. Una clave por entidad. Si usas título como clave, identificas incorrectamente ambos.

</details>

<details>
<summary>Intermedia · Sesiones</summary>

Dos filas Martillo si guardado correcto; antes ninguna fila nueva. Para afirmar persistencia se necesita recuperación real de misma base desde contexto nuevo.

</details>

<details>
<summary>Difícil · Persistencia</summary>

Se esperan 1 y 2, no 3. Si una ficha desaparece, revisa si SaveChanges se completó y si consulta misma base; refuta consulta equivocada verificando nombre de base. Sin un entorno EF6 y un motor de prueba no hay ejecución técnica; el dibujo es evidencia conceptual, no persistencia observada.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
