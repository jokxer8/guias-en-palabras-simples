# 08 · Pistas progresivas

[Capítulo](../capitulos/08-consulta-proyecta-y-distingue-seguimiento.md) · [Rectificación](08-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Escalar

<details>
<summary>Pista 1</summary>

Select de Titulo devuelve valor, no entidad rastreada.

</details>

<details>
<summary>Pista 2</summary>

A=2,B=0: cuál es positivo?

</details>

<details>
<summary>Pista 3</summary>

Lista resultado y número de entradas del contexto limpio.

</details>

<details>
<summary>Pista 4</summary>

Where(x=>x.Unidades>0).Select(x=>x.Titulo); materializa.

</details>

## Intermedia · Umbral

<details>
<summary>Pista 1</summary>

Al menos 3 incluye Silla=3.

</details>

<details>
<summary>Pista 2</summary>

Mesa 5, Silla3, Lámpara0: predice orden por título.

</details>

<details>
<summary>Pista 3</summary>

Registra dos títulos ordenados y contextos separados.

</details>

<details>
<summary>Pista 4</summary>

Where >=3, OrderBy Titulo, Select Titulo; otro contexto para consulta normal.

</details>

## Difícil · Seguimiento

<details>
<summary>Pista 1</summary>

AsNoTracking devuelve entidades sin rastreo automático; no quita permisos.

</details>

<details>
<summary>Pista 2</summary>

Define A0,B2,C6, qué títulos se seleccionan con >=2?

</details>

<details>
<summary>Pista 3</summary>

Compara tres consultas en contextos nuevos: proyección escalar, entidad normal, entidad sin seguimiento.

</details>

<details>
<summary>Pista 4</summary>

Materializa cada consulta por separado; registra Count de entradas y no llames SaveChanges.

</details>
