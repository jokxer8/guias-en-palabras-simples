# 05 · Comunica componentes con entradas y salidas

[← Capítulo 04](04-condiciones-listas-e-identidad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 06](06-directivas-host-y-accesibilidad.md)

Imagina un mostrador con dos tarjetas para elegir una ruta. Las tarjetas se parecen, pero llevan nombres distintos. Si alguien pulsa una, el mostrador debe saber qué ruta eligió sin confundir las dos.

**Capacidad:** pasar datos del componente padre al hijo y comunicar una selección del hijo al padre. **Requisitos:** [componentes y plantilla](02-componentes-plantillas-y-estilos.md), [señales y clic](03-estado-datos-y-eventos.md), [identidad](04-condiciones-listas-e-identidad.md). Puedes realizar una traza con papel o ejecutar en el [entorno de práctica](../PREPARA-TU-ENTORNO.md).

**Recupera:** dónde estaba el valor de una señal y quién modificaba ese valor en el capítulo 03?

## Aprende cada pieza

Una vista es lo que el componente presenta mediante su plantilla. El padre aloja otras piezas dentro de su vista; el hijo tiene selector propio, clase y plantilla. Así una misma tarjeta puede usarse dos veces sin duplicar su definición.

- Entrada (input): dato que el padre proporciona al hijo. En el hijo, `nombre = input.required<string>()` declara una entrada de texto obligatoria. `required` indica que quien lo use debe proporcionar el valor; los signos `< >` rodean el tipo, `string` significa texto. En la vista leemos `nombre()` porque es una señal de entrada. No se cambia con set desde el hijo.
- Salida (output): evento propio del componente. `elegido = output<string>()` declara una salida que transporta texto. `this.elegido.emit(this.nombre())` significa emitir el texto actual recibido, no cambiar el estado del padre directamente. El padre decide qué hacer.
- En la plantilla del padre, `<app-tarjeta [nombre]="'Norte'"></app-tarjeta>` asigna a la entrada una expresión cuyo valor es Norte. Corchetes exteriores enlazan la propiedad; comillas dobles delimitan el atributo y simples delimitan el texto TypeScript interior.
- `(elegido)="guardar($event)"` escucha la salida. Los paréntesis indican evento; `$event` es el dato emitido, no necesariamente un evento nativo del navegador. `guardar(valor: string)` recibe ese dato en un parámetro de texto, dos puntos anuncian su tipo.
- El padre importa la clase del hijo mediante `imports: [Tarjeta]`, una lista de clases disponibles en la plantilla. La declaración del hijo va primero en este archivo para que la referencia ya exista. Las llaves de import agrupan nombres de API; `export class` permite que una clase sea referenciada desde otros archivos.

![La entrada baja y la salida sube](../assets/mapa-05.svg)

En proyectos antiguos verás `@Input()` y `@Output()` con EventEmitter. Son API compatibles que sigue documentando Angular; aquí usamos las funciones modernas input/output, sin exigir aprender ambas sintaxis ahora. No confundas una salida con un clic DOM que se propaga automáticamente: la salida necesita un receptor.

## Construye dos tarjetas

En el proyecto de laboratorio, conserva el anfitrión app-root y sustituye el contenido de src/main.ts. Lee primero solo la clase Tarjeta: su botón llama a elegir y su texto procede de la entrada. Después lee la clase Mostrador: enlaza dos valores, escucha ambas salidas y guarda la selección.

Antes de mirar la comparación, escribe qué se verá inicialmente y después de pulsar Sur, después Norte y otra vez Sur. Identifica dónde se guarda la selección.

```typescript
import { Component, input, output, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-tarjeta',
  standalone: true,
  template: '<button type="button" (click)="elegir()">{{ nombre() }}</button>'
})
export class Tarjeta {
  nombre = input.required<string>();
  elegido = output<string>();
  elegir() { this.elegido.emit(this.nombre()); }
}

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [Tarjeta],
  template: `<h1>Rutas</h1>
<app-tarjeta [nombre]="'Norte'" (elegido)="guardar($event)"></app-tarjeta>
<app-tarjeta [nombre]="'Sur'" (elegido)="guardar($event)"></app-tarjeta>
<p>Selección: {{ seleccion() }}</p>`
})
export class Mostrador {
  seleccion = signal('Ninguna');
  guardar(valor: string) { this.seleccion.set(valor); }
}
bootstrapApplication(Mostrador);
```

<details>
<summary>Después de predecir: compara la traza</summary>

Los botones dicen Norte y Sur. El párrafo comienza Selección: Ninguna, luego Selección: Sur, Norte y Sur. Cada tarjeta emite su propio nombre; ninguna guarda la selección general. Cambia únicamente la entrada Sur por Costa y repite: el botón y su valor emitido cambian sin modificar la plantilla del hijo. El otro botón sigue Norte.

</details>

### Diagnóstico

Si ambas tarjetas seleccionan Norte, puede que elegir emita un texto fijo en vez de leer nombre(). La selección Norte por sí sola no distingue el defecto. Haz clic en la segunda tarjeta y contrasta lo emitido con lo recibido por guardar. Recupera la lectura de la entrada. Si el texto de ambos botones es correcto pero nunca cambia el párrafo, revisa que los receptores usen el nombre exacto de la salida, que $event se entregue al método y que este cambie la señal del padre. Si la entrada requerida está ausente, el compilador de plantilla puede señalarlo; no cambies a una entrada opcional para ocultar una omisión. Usa entradas y salidas para comunicar piezas próximas; no para repartir copias independientes de un estado común.

## Prácticas independientes

- **Fácil · Materiales:** adapta una tarjeta con entrada texto `material` y salida `pedido`. Un padre muestra «Sin pedido» y dos hijos con «Cuerda» y «Papel». Entrega clase y plantilla de ambas piezas y tabla de estados antes del clic y al pulsar Papel y Cuerda. Criterio: cada hija muestra y emite su entrada; solo el padre guarda el último pedido.
- **Intermedia · Horarios:** usa una entrada numérica (tipo number) `hora` y una salida numérica `avisado`. Padre con señal seleccion = signal(0), dos tarjetas de hora 8 y 11; muestra la hora seleccionada. Además un botón del padre `Cambiar segunda` cambia la segunda hora de 11 a 14 en una señal. Enlaza su lectura a la segunda tarjeta. Entrega clases, plantilla y traza clic 11, cambiar segunda, clic 14, clic 8. Criterio: cambiar entrada no equivale a emitir salida; la selección anterior se conserva hasta otro clic.
- **Difícil · Dos fallos:** una hija muestra su entrada etiqueta() y declara salida `enviado = output<string>()`, pero elegir() llama `this.enviado.emit('Rojo')`. El padre muestra señal `ultimo = signal('Sin elegir')` y tiene `guardar(valor: string) { this.ultimo.set(valor); }`; la primera etiqueta es Rojo, la segunda Azul, sus receptores son `(enviado)="guardar($event)"` y `(enviado)="guardar('Rojo')"`, respectivamente. Entrega dos cambios mínimos (uno en hijo, otro en plantilla padre) y traza del fallo, reparar solo hijo y reparar ambos para clic Azul seguido de Rojo. Criterio: ambas reparaciones son necesarias para obtener valor de la segunda tarjeta, y el primero permanece correcto. No muevas estado al hijo.

[Pistas graduales](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.

- **24 h:** tarjeta de entrada «Lago», salida emitida al pulsar; padre inicialmente «Ninguna». Anota dato hacia abajo y dato hacia arriba.
- **7 días:** dos tarjetas con IDs numéricos 5 y 8; padre carga segunda con 12 antes de pulsarla. Contrasta valor de entrada, selección anterior y nueva salida.
- **30 días:** un padre usa `(elegido)="guardar('A')"` en dos tarjetas A y B; la hija emite nombre(). Propón cambio mínimo y una prueba que detecta el fallo, incluso si ambas etiquetas visibles son correctas.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-05). El módulo 2 (05–08) cierra en [08](08-servicios-e-inyeccion.md); su recuperación acumulativa empieza al finalizarlo.

**Fuentes primarias:** [entradas](https://angular.dev/guide/components/inputs), [salidas](https://angular.dev/guide/components/outputs), [componentes](https://angular.dev/guide/components), consultadas 30/12/2026. **Verificación y evidencia:** contraste documental de datos, eventos y estados. **Pendiente:** compilación y ejecución Angular, navegador y observación con estudiantes.

[Continúa con el capítulo 06](06-directivas-host-y-accesibilidad.md).
