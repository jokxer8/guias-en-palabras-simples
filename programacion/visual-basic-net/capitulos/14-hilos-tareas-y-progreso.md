# 14 · Hilos, tareas y progreso

[← Capítulo 13](13-windows-forms-y-wpf.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [15 · Pruebas, mantenimiento y extensiones](15-pruebas-mantenimiento-y-extensiones.md)

**Meta:** Mostrar progreso sin bloquear deliberadamente la ventana y recuperar el botón al terminar.

## Antes de empezar

Una aplicación revisa tres datos; la persona quiere ver que avanza y no pulsar el botón varias veces. Ejecutar una espera larga dentro del evento de interfaz impediría atender mensajes de ventana. Una tarea representa trabajo que termina más adelante; no equivale necesariamente a un hilo (una secuencia de ejecución). El ejemplo simula esperas, no inicia procesos externos.

**Preparación:** conserva un proyecto WinForms autorizado como en [13](13-windows-forms-y-wpf.md), agrega Button Procesar y Label Progreso. Los conceptos pueden comprobarse en papel. No necesitas cambiar el proyecto anterior si no tienes entorno.

## Las piezas que vas a usar

- Imports System.Threading.Tasks permite nombrar Task. Async Sub es adecuado para este controlador de evento; las operaciones reutilizables que devuelven trabajo pendiente se declaran Async Function y Task. Await espera sin bloquear el hilo de interfaz durante una tarea incompleta; Task.Delay(200) representa una espera de 200 milisegundos, no trabajo paralelo.
- Enabled = False impide una nueva pulsación; True habilita. For i As Integer = 1 To total recorre enteros inclusive; Next avanza. CStr convierte cada entero; & une textos; "/" es separador textual, no división en este contexto.
- Try/Catch ex As Exception/Finally distingue el fallo y asegura una limpieza al abandonar el bloque; Finally no significa éxito. Progreso.Text informa el estado. El retorno al contexto de interfaz del evento WinForms tras Await permite actualizar controles allí.
- Task.Run puede enviar trabajo de CPU al grupo de hilos, pero no se deben manipular controles desde ese trabajo. Progress(Of Integer) puede publicar progreso en el contexto capturado al construirse en UI; no lo usamos en este ejercicio, porque no enviamos cálculo a otro hilo.

## Del problema al ejemplo

**Predice primero:** Con total = 3, cuál es el estado inicial, cuáles avances y cuándo vuelve a habilitarse el botón? Si ocurre un error después de 1/3, debe decir «Terminado»?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Usuario inicia → Espera sin bloquear → Fin o fallo: liberar](../assets/mapa-14.svg)

~~~vb
Option Strict On
Imports System.Threading.Tasks
Public Class Form1
    Private Async Sub Procesar_Click(sender As Object, e As EventArgs) Handles Procesar.Click
        Procesar.Enabled = False
        Progreso.Text = "0/3"
        Try
            Dim total As Integer = 3
            For i As Integer = 1 To total
                Await Task.Delay(200)
                Progreso.Text = CStr(i) & "/" & CStr(total)
            Next
            Progreso.Text = "Terminado"
        Catch ex As Exception
            Progreso.Text = "Falló: " & ex.Message
        Finally
            Procesar.Enabled = True
        End Try
    End Sub
End Class
~~~

Añade el procedimiento a la clase Form1 existente. Se esperan estados 0/3, 1/3, 2/3, 3/3 y Terminado. El último progreso y Terminado podrían dibujarse en el mismo repintado; no prometemos ver cada cuadro. El botón permanece deshabilitado durante el trabajo. Para una prueba ficticia de fallo añade justo después de Await: If i = 2 Then Throw New InvalidOperationException("Ensayo"). Throw genera la excepción y New construye su objeto; el mensaje de error aparece en lugar de Terminado y Finally habilita el botón. Retira la línea de prueba. Cambia solo el código en un proyecto ficticio.

</details>

## Cuándo utilizarlo

Para esperas de E/S o tareas largas cuya interfaz debe atender al usuario. Para CPU intensiva evalúa trabajo de fondo y comunicación de progreso; evita Thread.Sleep dentro del evento, y nunca actualices UI desde un hilo ajeno directamente.

## Tres retos independientes

Resuelve con datos ficticios. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación. No consultes las claves antes de intentar ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Modelo con total 3, sin fallo. | Traza orden y estado Enabled; separa progreso lógico de repintado. |
| Intermedia | Total 4: adapta también el texto inicial; simula fallo en i=3. | Registra avances hasta 2/4 y fallo, nunca Terminado; botón vuelve. |
| Difícil | Una versión usa Thread.Sleep en vez de Await Task.Delay y habilita solo al final del Try. Compara éxito y fallo en la segunda iteración. | Explica bloqueo potencial y botón inutilizable; corrige ambos y prueba las dos rutas. |

[Pistas progresivas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Total 2 sin fallo; traza botón.
- **7 días:** Total 5 con fallo en primera iteración.
- **30 días:** Total 4 con error final; explica el efecto de mover Terminado a Finally.

[Rectificación de los repasos, después de intentarlos](../practicas/14-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales consultadas el 30/12/2026: [Async en VB](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/concepts/async/) · [Progress](https://learn.microsoft.com/en-us/dotnet/api/system.progress-1).

[← Capítulo 13](13-windows-forms-y-wpf.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [15 · Pruebas, mantenimiento y extensiones](15-pruebas-mantenimiento-y-extensiones.md)
