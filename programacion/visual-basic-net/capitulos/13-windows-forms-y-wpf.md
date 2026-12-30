# 13 · Windows Forms y WPF

[← Capítulo 12](12-acceso-seguro-a-datos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-hilos-tareas-y-progreso.md)

**Meta:** Conectar datos con una interfaz, sin confundir el dato con su presentación.

## Antes de empezar

Una biblioteca presta de uno a cinco libros por visita. Hasta ahora comprobabas valores en consola; hoy la persona escribe en una ventana y pulsa un botón. La regla no cambia: una interfaz recoge entrada, solicita una decisión y presenta el resultado. Windows Forms organiza controles visuales y WPF permite describir la vista en XAML (lenguaje declarativo de interfaces); los dos son tecnologías de escritorio Windows, no páginas web.

**Preparación:** retoma los capítulos [03](03-opera-y-convierte-valores.md), [04](04-decisiones-y-cortocircuito.md) y [11](11-errores-y-depuracion.md). Trabaja en papel si no tienes un proyecto Windows Forms VB autorizado en Windows, con diseñador y SDK compatibles. No instales nada. En Form1 añade desde el diseñador un TextBox con propiedad Name Entrada, un Button llamado Consultar y un Label llamado Salida. Pon en Text del botón «Consultar». Name identifica el control en código; Text es lo visible.

## Las piezas que vas a usar

- Un evento notifica algo que ocurrió, como Click al pulsar un botón. Sub declara el procedimiento; Handles Consultar.Click lo conecta al botón. Los parámetros sender As Object y e As EventArgs representan quién avisó y los datos del evento; la coma separa parámetros.
- Integer.TryParse(Entrada.Text, cantidad) intenta convertir texto a entero, escribe el valor en cantidad por referencia y devuelve True si lo consigue. El punto accede a un miembro; Not invierte una condición. No uses el valor de cantidad si la conversión falla.
- If/ElseIf/Else distingue resultados mutuamente excluyentes; OrElse evalúa la segunda comparación solo cuando hace falta. < y > comparan límites; = asigna texto a Salida.Text. & une texto; CStr convierte un número a cadena.
- WPF utiliza controles y eventos también, pero su diseñador y XAML representan la disposición; sus mecanismos de enlace de datos (binding) conectan propiedades de un modelo a la vista. No copies un controlador WinForms pensando que compilará como WPF. Imágenes, medios y mapas son otras formas de representación: son panorama y no requieren recursos externos ni librerías.

## Del problema al ejemplo

**Predice primero:** Para texto "2", "0", "6" y "dos", predice lo que verá la persona. Luego cambia de 2 a dos; se conserva por error la respuesta antigua?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Entrada de texto → Evento y regla → Etiqueta actualizada](../assets/mapa-13.svg)

~~~vb
Option Strict On
Public Class Form1
    Private Sub Consultar_Click(sender As Object, e As EventArgs) Handles Consultar.Click
        Dim cantidad As Integer
        If Not Integer.TryParse(Entrada.Text, cantidad) Then
            Salida.Text = "Escribe un entero"
        ElseIf cantidad < 1 OrElse cantidad > 5 Then
            Salida.Text = "Entre 1 y 5"
        Else
            Salida.Text = "Aceptados: " & CStr(cantidad)
        End If
    End Sub
End Class
~~~

Escribe el procedimiento en la clase parcial Form1 existente, sin duplicar la clase si el IDE ya la creó. El diseñador genera las declaraciones de controles; no las declares de nuevo. 2 muestra Aceptados: 2; 0 y 6 muestran Entre 1 y 5; dos muestra Escribe un entero. Cada rama actualiza la etiqueta; si se omite la primera asignación, la respuesta de la consulta anterior puede quedar visible. La ventana no guarda préstamos: solo valida una intención. En WPF mantendrías esa regla, adaptando la interfaz y sus tipos; no confundir un enlace de datos con guardar en una base.

</details>

## Cuándo utilizarlo

Para aplicaciones de escritorio que requieren interacción. Mantén reglas comprobables separadas de dibujos sofisticados; no cargues imágenes ni mapas externos para esta práctica.

## Tres retos independientes

Resuelve con datos ficticios. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación. No consultes las claves antes de intentar ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Recoge 1, 3, 5 y 6 en el ejemplo. | Registra cada etiqueta e identifica límites e interior. |
| Intermedia | Nueva regla: de 2 a 8 inclusive. Prueba 1, 2, 5, 8, 9 y texto x. | Cambia solo comparaciones y mensaje; prueba interior válido. |
| Difícil | Entrada 4 seguida de vacía y luego 0. El panel deja Aceptados: 4 si la entrada no se convierte. | Identifica la rama sin asignación y comprueba que cada evento refresca la etiqueta. |

[Pistas progresivas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Consulta 5 y después z.
- **7 días:** Nueva regla 3..6; prueba 2,4 y 6.
- **30 días:** Simula 1, texto vacío, 5 con una etiqueta que se actualiza solo cuando el dato es válido.

[Rectificación de los repasos, después de intentarlos](../practicas/13-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales consultadas el 30/12/2026: [Eventos WinForms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/controls/events) · [WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/overview/).

[← Capítulo 12](12-acceso-seguro-a-datos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-hilos-tareas-y-progreso.md)
