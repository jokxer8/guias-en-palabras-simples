# 14 · Usa HTTP y administra recursos

[← Capítulo 13 ](13-coordina-tareas-hilos-y-progreso.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Protege datos y gestiona secretos

Una aplicación de escritorio consulta un servicio para leer un aviso. A veces llega una respuesta, otras veces hay error; leer cualquier texto como si fuera éxito produce mensajes engañosos. Trabajaremos únicamente con respuestas ficticias y aprenderemos a distinguir sus estados.

### Antes de continuar

**Requisitos:** Capítulos 06, 08, 12 y 13: recursos, intercambio de datos, errores y espera asíncrona. No se enviarán solicitudes de red.

**Recupera sin mirar:** Qué diferencia hay entre esperar una tarea y bloquear una interfaz?

## Las piezas que vas a usar

- HTTP es un protocolo de petición y respuesta. GET solicita una representación; HTTPS añade protección del transporte, sin garantizar que el contenido recibido sea verdadero. Un servidor escucha conexiones en un puerto (número que distingue un servicio de red); correo utiliza otros protocolos como SMTP. Nada de ello requiere abrir puertos en esta práctica.
- El código de estado distingue clases: 200–299 éxito HTTP; 404 recurso no encontrado en esa petición; 500 error del servidor. Una respuesta exitosa aún puede contener contenido inesperado o vacío. Una excepción de transporte significa que no se obtuvo una respuesta utilizable; no inventes un estado 404.
- `HttpClient` es un cliente HTTP reutilizable. Cuida su ciclo de vida: no crees y destruyas uno por petición en un bucle. `HttpResponseMessage` representa una respuesta y se libera al terminar de usarla. `using (...)` delimita el recurso desechable; las llaves { } indican el bloque, `=` asigna, `.` selecciona un miembro, y `await` espera sin bloquear innecesariamente.
- `GetAsync` recibe una URI (dirección de recurso); `IsSuccessStatusCode` es verdadero para 2xx. `if` permite decidir; `!` invierte una condición booleana. `return` termina el método. `ReadAsStringAsync` lee el cuerpo como texto. MostrarEstado y MostrarTexto son funciones ficticias del proyecto, no métodos de la biblioteca.

## Del ejemplo a una hipótesis

**Predice primero:** Una respuesta 200 trae texto vacío; otra es 404 con un mensaje escrito. Cuál cumple HTTP exitoso y cuál permite anunciar un aviso real sin validación adicional?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

Fragmento de diseño dentro de un método async en Framework 4.8, con cliente ya creado y URI de un laboratorio autorizado:

~~~csharp
using (HttpResponseMessage respuesta = await cliente.GetAsync(uri))
{
    if (!respuesta.IsSuccessStatusCode)
    {
        MostrarEstado(respuesta.StatusCode.ToString());
        return;
    }
    MostrarTexto(await respuesta.Content.ReadAsStringAsync());
}
~~~

La conversión `ToString()` devuelve texto del estado (puede ser nombre, no número). El fragmento evita mostrar el cuerpo de una respuesta de error como aviso correcto; todavía debe validar el contenido según la regla del programa. Una excepción de red puede ocurrir antes de disponer de respuesta: el controlador captura el fallo esperado y registra contexto sin secretos. En la traza ficticia 200 «Aviso A» → aviso; 200 vacío → HTTP correcto sin aviso utilizable; 404 «No existe» → error HTTP; sin respuesta por transporte → fallo de conexión. Si cambias el código a 500, no debe verse como dato. No se realizó ninguna petición.

</details>

![Petición ficticia → Estado y contenido → Libera respuesta](../assets/mapa-14.svg)

### Cuándo usarlo

Para diseñar clientes de servicios HTTP en aplicaciones de escritorio. No uses HTTPS como prueba de permisos, ni diagnostiques conexión a partir de un único estado. No compartas URL con credenciales ni abras puertos.

### Prácticas independientes

Entrega tus predicciones, la traza razonada y, si dispones de un laboratorio ya preparado, el resultado real por separado. No abras soluciones antes de intentar.

#### 1 · Fácil — Clasifica respuestas

Tabla: A=200 «A», B=204 vacío, C=404 «B», D=sin respuesta por transporte. La regla requiere texto no vacío y estado 2xx para mostrar aviso.

**Aceptación:** Distingue protocolo, contenido y transporte; explica qué muestra la interfaz.

#### 2 · Intermedia — Administra tres recursos

Cliente C reutilizado consulta tres respuestas R1=200, R2=500, R3=200. Diseña ciclo de vida; R2 termina con salida anticipada.

**Aceptación:** Cada respuesta se libera incluso si se sale antes; cliente sobrevive las consultas hasta final.

#### 3 · Difícil — Prueba frontera y caída

Respuestas de prueba 199, 200, 299, 300 con cuerpo «X» y una excepción sin respuesta. Escribe pruebas de la clasificación sin hacer red.

**Aceptación:** Los cuatro límites y la ausencia de respuesta discriminan errores de comparación.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Clasifica 200 con cuerpo vacío y 500 con texto.
- **7 días:** Traza vida de un cliente y dos respuestas si la segunda no es exitosa.
- **30 días:** Aplica regla de contenido no vacío a 299 y a 300, ambas con texto.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-14).

El repaso acumulativo del módulo comienza después de completar y evaluar el tramo correspondiente. No adelantes ese intervalo.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [HttpClient en Framework 4.8](https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclient?view=netframework-4.8) · [TPL](https://learn.microsoft.com/en-us/dotnet/standard/parallel-programming/task-based-asynchronous-programming).

[← Capítulo 13 ](13-coordina-tareas-hilos-y-progreso.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Protege datos y gestiona secretos
