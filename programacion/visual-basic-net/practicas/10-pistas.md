# 10 · Pistas graduales

[← Capítulo](../capitulos/10-archivos-compresion-y-using.md) · [Rectifica tu solución](10-rectifica-tu-solucion.md)

Intenta primero sin ayuda; registra cada pista que abras.

## Fácil

<details>
<summary>Pista 1</summary>

Una entrada tiene nombre interno y contenido.

</details>

<details>
<summary>Pista 2</summary>

Cuál nombre buscarás después de crear la entrada?

</details>

<details>
<summary>Pista 3</summary>

Escribe, abre Create, cierra, abre Read.

</details>

<details>
<summary>Pista 4</summary>

Using archivo As ZipArchive = ZipFile.Open(..., ZipArchiveMode.Create)

</details>


## Intermedia

<details>
<summary>Pista 1</summary>

No basta comprobar el paquete.

</details>

<details>
<summary>Pista 2</summary>

Qué archivo existe en 10b aunque el ZIP no exista?

</details>

<details>
<summary>Pista 3</summary>

Coloca ambas condiciones antes de WriteAllText.

</details>

<details>
<summary>Pista 4</summary>

If File.Exists(origen) OrElse ... Then

</details>


## Difícil

<details>
<summary>Pista 1</summary>

Leer origen no demuestra contenido del paquete.

</details>

<details>
<summary>Pista 2</summary>

Dónde se especifica el nombre interno al crear y leer?

</details>

<details>
<summary>Pista 3</summary>

Tras End Using, compara la entrada esperada con la buscada.

</details>

<details>
<summary>Pista 4</summary>

GetEntry("...") y ReadToEnd deben actuar sobre la misma entrada creada.

</details>

