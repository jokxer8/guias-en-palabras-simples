# Rectificación de evaluaciones · .NET Framework desde cero

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

No consultes antes de resolver. El primer apartado responde al caso original; las secciones de comprobaciones discriminantes responden a las ampliaciones 3.1. Estos resultados son predicciones editoriales, no ejecución nueva.

<a id="modulo-1"></a>

## Módulo 1

<details><summary>Revisión del caso Inventario en consola Windows</summary>

Texto Regla; fecha fija 2027-04-09; culturas pueden variar separador sin cambiar dato. Consulta [0,1], conteo 2. Evidencia de destino y build, no ejecución moderna equivalente.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>

<a id="modulo-2"></a>

## Módulo 2

<details><summary>Revisión del caso Intercambio de fichas</summary>

Alias observa los cambios, lista distinta no. Código válido depende del patrón elegido, inválido no entra, retirada no persiste. Lectura JSON/XML conserva miembros configurados; copia ZIP cotejada por contenido, no nombre. No borrar ni usar producción.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>


## Comprobaciones discriminantes y recuperación 3.1

<details>
<summary>Módulo 1 · Comprueba la competencia concreta</summary>

Texto Regla; fecha 2027-04-09 en ambas culturas; 2.50/2,50. <3 produce 0,1 (2); <=3 produce 0,1,3 (3); <0 vacío. Una solución que ignora operador o cuenta lista original falla.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-1).

</details>

<a id="recuperacion-1"></a>

<details>
<summary>Módulo 1 · Rectificación de recuperación</summary>

24 h: Se conservan tres elementos (0,3,3); destino y runtime deben verificarse por separado.

7 días: Tiza, fecha fija, 0.00/0,00, selección 0,2,2 (3). 30 días: 4.50/4,50 mismo decimal; <3 0,1 (2), <=3 0,1,3 (3).

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).

</details>

<details>
<summary>Módulo 2 · Comprueba la competencia concreta</summary>

Alias ve 2 fichas y lista independiente 0; AB válido, A y ab inválidos; retirada deja ausencia. Cantidad cero se conserva; Unidad se omite en JSON al quitar DataMember de clase DataContract, XML público puede conservarla. Dos formatos se leen y cotejan. Si ZIP existe el centinela sigue, elige destino nuevo. Detecta alias confundido como copia, patrón permisivo y campo perdido.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-2).

</details>

<a id="recuperacion-2"></a>

<details>
<summary>Módulo 2 · Rectificación de recuperación</summary>

24 h: Alias comparte referencia, copia independiente no; persistencia exige escribir y recuperar miembros, no solo conservar objeto.

7 días: alias 2, independiente 0; AA válida; caché ausente tras retirar; Silla/0/pieza recuperados. 30 días: restaura DataMember en copia y compara unidad/cero; elige ZIP nuevo, original intacto.

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).

</details>
