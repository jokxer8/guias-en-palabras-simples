# 01 · Rectifica tu solución

[Capítulo](../capitulos/01-crea-una-macro-de-practica-segura.md) · [Pistas](01-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Biblioteca lista</summary>

En un módulo del .xlsm escribe `Sub Aviso()`, `MsgBox "Biblioteca lista"` y `End Sub` en tres líneas. Ejecuta desde el editor. Debe aparecer Biblioteca lista, sin comillas. Si no aparece revisa que el cursor esté dentro del procedimiento; repite y compara A1 antes/después.

</details>

<details>
<summary>Intermedia · Dos avisos</summary>

Una solución son dos procedimientos en el mismo módulo estándar:
~~~vb
Sub Entrada()
    MsgBox "Comienza"
End Sub
Sub Salida()
    MsgBox "Termina"
End Sub
~~~
Coloca el cursor dentro de Entrada y ejecuta; después dentro de Salida. Cada bloque se cierra con End Sub, y el cursor indica qué procedimiento ejecutar. Invoca ambos por separado. Si siempre sale el mismo mensaje, verifica el nombre de macro seleccionado, no cambies la seguridad. Comprueba la hoja intacta.

</details>

<details>
<summary>Difícil · Conservación</summary>

Una respuesta completa puede guardar estas tres macros en el mismo módulo:
~~~vb
Sub Uno()
    MsgBox "Inicio"
End Sub
Sub Dos()
    MsgBox "Revisión"
End Sub
Sub Tres()
    MsgBox "Fin"
End Sub
~~~
Antes de ejecutar, anota qué mensaje corresponde a cada nombre y observa una celda vacía A1. Guarda Laboratorio.xlsm, ciérralo y reabre esa ruta; comprueba los tres nombres, mensajes y A1. Si faltan módulos, confirma ruta/extensión y recupera tu copia; si la política bloquea macros, deja ejecución pendiente.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

La línea del procedimiento será `MsgBox "Inicia la revisión de tareas"`. El cuadro de mensaje muestra el texto, sin comillas, y ninguna celda se modifica. Si el módulo no está al volver a abrir, comprueba en qué formato y carpeta guardaste el libro.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
