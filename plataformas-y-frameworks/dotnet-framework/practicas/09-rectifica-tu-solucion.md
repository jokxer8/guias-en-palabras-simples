# 09 · Rectifica tu solución

[Capítulo](../capitulos/09-gestiona-dependencias-con-nuget.md) · [Pistas](09-pistas.md)

Modelos razonados; consulta después de intentar. No son registros de ejecución.

<details>
<summary>Fácil · Restauración</summary>

La primera fila permite reponer la versión declarada. Si falta, registra el bloqueo: la segunda cambiaría versión y la tercera origen. Una regla que elige la versión máxima fallaría aun con destino válido. Repite con declaración 3.2.0 y ahora la segunda fila sí corresponde.

</details>

<details>
<summary>Intermedia · Compatibilidad</summary>

Primera incompatible; segunda versión distinta; tercera requiere revisión. No se restaura sin resolver la tercera verificación. La versión exacta no basta. Si esa fila recibe aprobación de licencia/seguridad y se confirma integridad/origen, se vuelve candidata.

</details>

<details>
<summary>Difícil · Dependencia indirecta</summary>

Editor sí coincide; la versión requerida de Base no está disponible en origen aprobado. No sustituir 2.0.0, ni aceptar B. Pide publicación y revisión de Base 2.1.0 en A y vuelve a comprobar la cadena. Si A la añade y cumple requisitos, la restauración se vuelve viable. Una regla que solo comprueba la dependencia directa falla antes de esa adición.

</details>

Registra tu autonomía y repite el nuevo caso antes de cerrar.
