# 13 · Coordina tareas, hilos y progreso

[← Capítulo 12 ](12-diagnostica-errores-y-prueba-reglas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 14](14-usa-http-y-administra-recursos.md)

Una aplicación de escritorio revisa tres archivos. Mientras trabaja, la ventana debe seguir respondiendo y mostrar el progreso. Aprenderás a separar el trabajo, la espera y la actualización de pantalla: no necesitas abrir archivos reales ni instalar nada.

### Antes de continuar

**Requisitos:** Capítulos 02, 06, 11 y 12: ejecución, archivos, responsabilidades y errores. Dibuja primero las trazas; el código C# es un fragmento para un proyecto Framework 4.8 con interfaz y entorno de prueba preparado.

**Recupera sin mirar:** Qué función tiene una excepción y por qué conviene separar una regla del origen de los datos?

## Las piezas que vas a usar

- Un hilo es una secuencia de ejecución. Una tarea (`Task`) representa trabajo que terminará con un resultado, una cancelación o un error; no equivale necesariamente a un hilo nuevo.
- `async` permite que un método use `await` para esperar una tarea sin bloquear el hilo mientras está incompleta. `Task.Run` sirve para delegar trabajo intensivo de cálculo al grupo de hilos; una espera de entrada/salida asíncrona ya ofrecida por una biblioteca no necesita envolverla en otro hilo. `await` no garantiza que el trabajo sea paralelo.
- `Progress<int>` recibe cantidades enteras: los signos < y > indican un tipo genérico. `IProgress<int>` es su contrato; `Report` envía una cantidad. Si construyes `Progress<int>` en el hilo de interfaz con su contexto activo, las notificaciones se publican allí. No modifiques controles directamente desde un trabajador.
- El fragmento usa `=>` para una función breve (recibe n y muestra n), `new` para crear un objeto, `.` para acceder a sus miembros, paréntesis para argumentos, y el punto y coma para terminar instrucciones. `await` permite que el controlador continúe tras finalizar el trabajo. La palabra `try` delimita el trabajo vigilado y `catch` atiende una excepción; una tarea fallida no es un resultado correcto.
- En esta interfaz ficticia, `Mostrar` es una función existente que recibe la cantidad, y `RevisarDatos` es una función existente que revisa la colección y llama a `Report` cuando termina una fila. No son métodos incluidos por .NET.

## Del ejemplo a una hipótesis

**Predice primero:** Si solo terminan dos revisiones de tres y la última falla, puede el panel mostrar 3 de 3 como éxito? Qué estado habrá antes de que termine la tarea?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

Fragmento conceptual dentro de un controlador asíncrono de interfaz (no programa autónomo):

~~~csharp
IProgress<int> progreso = new Progress<int>(n => Mostrar(n));
await Task.Run(() => RevisarDatos(progreso));
~~~

La función sin argumentos `() => ...` se entrega al trabajador, no se ejecuta directamente al declararla. En el ejemplo ficticio, la revisión de A y B termina; la de C lanza una excepción. Una traza posible: inicio 0/3; notificaciones 1/3 y 2/3; tarea fallida. No afirmes el orden exacto de repintados ni tiempos: la publicación del progreso puede ser asíncrona. El controlador debe capturar el error en el límite de la interfaz, conservar el último recuento válido y anunciar fallo. Si no hay filas, no calcules un porcentaje dividiendo entre cero: muestra 0/0 y «sin filas». Si sustituyes la tarea por una API de lectura asíncrona, espera esa API directamente. No uses `.Wait()` ni `.Result` en la interfaz para aguardar trabajo asíncrono.

</details>

![Interfaz → Trabajo separado → Progreso y cierre](../assets/mapa-13.svg)

### Cuándo usarlo

Cuando una ventana espera una operación o revisa una colección. No crees hilos manualmente por cada fila; mide antes de separar trabajo y evita controles desde el trabajador.

### Prácticas independientes

Entrega tus predicciones, la traza razonada y, si dispones de un laboratorio ya preparado, el resultado real por separado. No abras soluciones antes de intentar.

#### 1 · Fácil — Cuenta filas válidas

Colección A,B,C,D. A, B y C terminan; D falla. Escribe traza de recuento y estado final, luego repite con colección vacía.

**Aceptación:** El avance refleja solo revisiones terminadas, el estado final no oculta error y no hay división por cero.

#### 2 · Intermedia — Escoge la espera

Caso A: cálculo de suma de 10 000 valores; B: biblioteca ofrece lectura asíncrona local; C: ventana solo pinta el contador. Asigna estrategia y explica quién toca los controles.

**Aceptación:** Diferencia cálculo de espera y protege el hilo de interfaz.

#### 3 · Difícil — Distingue fallo y demora

Dos tareas ficticias: X termina con 5 registros de 5; Y termina con error tras 2 de 5. Propón mensajes, una prueba de excepción y otra con cero filas.

**Aceptación:** Distingue finalización correcta de error y registra un caso negativo independiente.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Traza 2 de 4 completadas y fallo en la tercera.
- **7 días:** Dado cálculo, una API asíncrona y una etiqueta, separa las tres responsabilidades.
- **30 días:** Sin filas, diseña salida sin porcentaje inválido.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-13).

El repaso acumulativo del módulo comienza después de completar y evaluar el tramo correspondiente. No adelantes ese intervalo.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [Programación basada en tareas](https://learn.microsoft.com/en-us/dotnet/standard/parallel-programming/task-based-asynchronous-programming) · [Progress<T> en Framework 4.8](https://learn.microsoft.com/en-us/dotnet/api/system.progress-1?view=netframework-4.8).

[← Capítulo 12 ](12-diagnostica-errores-y-prueba-reglas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 14](14-usa-http-y-administra-recursos.md)
