# 03 · Estado, enlace de datos y eventos

[← Capítulo 02](02-componentes-plantillas-y-estilos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 04](04-condiciones-listas-e-identidad.md)

En una mesa de préstamo quedan tres tarjetas. Cada vez que alguien toma una, la persona encargada cambia el cartel. Si la pantalla dice tres después de entregar una tarjeta, ya no representa la realidad de la mesa.

**Capacidad:** representar una cantidad cambiante, mostrar su valor y limitar una acción con un botón. **Requisitos:** [01, montaje](01-que-es-angular-y-primera-app.md), [02, plantilla y CSS](02-componentes-plantillas-y-estilos.md) y [preparación](../PREPARA-TU-ENTORNO.md). Puedes resolver cada traza sin instalar Angular. Para ejecutar usa un entorno compatible.

**Recupera sin mirar:** dónde escribiste la plantilla y dónde escribiste el título de pestaña? Cuál es la relación entre selector y anfitrión? Vuelve al ejemplo de 02 si lo necesitas.

## Las piezas antes de programar

El **estado** es información que puede cambiar mientras la aplicación funciona. Una señal de Angular conserva un valor y permite al framework detectar modificaciones. Dentro de la clase, `turnos = signal(3);` crea una propiedad llamada turnos con valor inicial 3. El signo igual asigna el resultado de crear la señal, el número va entre paréntesis; el punto y coma termina la declaración. Importaremos signal junto con Component (coma entre nombres).

- `turnos()` lee el valor de la señal; no es lo mismo que escribir la palabra turnos. `{{ turnos() }}` es interpolación: las dobles llaves indican que Angular evaluará lo que hay dentro para mostrar texto actualizado.
- Un botón HTML se escribe `<button type="button">Tomar</button>`. El atributo type evita que actúe como envío de formulario. Una reacción a una acción es un evento: `(click)="tomar()"` utiliza paréntesis alrededor del nombre del evento y llama a un método de la clase cuando se pulsa.
- Un método es una acción con nombre. `tomar() { ... }` agrupa instrucciones entre llaves; los paréntesis aquí indican que no recibe argumentos. `this.turnos` accede a la señal de esta instancia, no a una variable aparte. El punto accede a la propiedad o método. `this.turnos.set(2)` cambia el valor a 2; `this.turnos.set(this.turnos() - 1)` lee el actual, resta uno y guarda el resultado. El signo más (+) suma: para añadir una unidad, lee el valor y suma 1 antes de guardarlo con set.
- `turnos() === 0` pregunta si su valor es exactamente cero, con triple igual para comparar tipo y valor. Es diferente de asignar con un solo igual. Su resultado es verdadero o falso. `[disabled]="turnos() === 0"` enlaza una propiedad booleana del botón: corchetes alrededor del nombre de la propiedad, no del valor. Si es verdadera, el botón nativo queda deshabilitado.
  
![Leer el estado y reaccionar al evento](../assets/mapa-03.svg)

## Construye el control de tarjetas

Conserva el HTML anfitrión con app-root y título Biblioteca de prueba del capítulo 01. En src/main.ts empieza solo por la señal y el párrafo, luego añade el botón y el método, por último el enlace disabled. Antes de pulsar, predice la cantidad inicial, el valor después de dos pulsaciones y qué ocurre en la cuarta. El propósito de disabled es impedir la acción desde la interfaz cuando falta tarjeta, no validar una reserva real en un servidor.

```typescript
import { Component, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `<h1>Préstamo de tarjetas</h1>
<p>Quedan {{ turnos() }}</p>
<button type="button" (click)="tomar()" [disabled]="turnos() === 0">Tomar tarjeta</button>`
})
export class Prestamo {
  turnos = signal(3);
  tomar() {
    this.turnos.set(this.turnos() - 1);
  }
}

bootstrapApplication(Prestamo);
```

<details>
<summary>Después de predecir: compara tu traza</summary>

Inicial: 3 y botón habilitado. Los clics aceptados muestran 2, 1 y 0. Con cero el botón queda deshabilitado y un cuarto clic de usuario no realiza otra entrega. Si no se modifica la señal con set, el valor no cambia. Cambia el valor inicial a 1, verifica el clic único y restaura 3. El título de pestaña permanece igual. No invoques tomar() directamente: el ejemplo protege la interacción con el botón, no todas las llamadas posibles ni concurrencia. Una validación de negocio necesitará su propia comprobación.

</details>

### Diagnóstico

Si siempre se muestra el número 3, examina si el método guarda una cantidad fija en vez de leer la actual y restarle uno. Compara estados interiores, no solo el inicial. Si el botón parece deshabilitado desde el comienzo, revisa los corchetes de la propiedad y la expresión, no escribas disabled como atributo literal permanente. Restaura el enlace, prueba una cantidad positiva y cero. Si no se actualiza texto, comprueba la llamada turnos() dentro de dobles llaves. Lee primero la consola si hay error de compilación.

## Prácticas independientes

- **Fácil · Fichas:** comienza con 2 fichas y crea un botón «Entregar» que baje una por clic. Muestra «Fichas:» seguido del valor. Impide clic con cero. Entrega fragmento de clase y template, predicción y traza para tres clics de usuario. Aceptación: valor inicial, estado tras cada acción y deshabilitación solo cuando no queden.
- **Intermedia · Pegatinas:** comienza con 1 pegatina y muestra su total. Un botón «Añadir» suma una por clic, otro «Retirar» resta una y solo este se deshabilita a cero. Prueba Retirar, Retirar, Añadir, Añadir, Retirar. Entrega clase, template y tabla de estados con valor y habilitación de ambos botones. La segunda retirada no debe cambiar nada; añadir debe seguir disponible cuando no hay pegatinas.
- **Difícil · Cartel de pases:** se disponen inicialmente de cuatro pases. La interfaz está montada correctamente, muestra pases() con interpolación, y usa `[disabled]="pases() === 0"`; pero el método entregar ejecuta `this.pases.set(1);`. El encargo exige disminuir exactamente uno por clic. Predice cuatro clics y uno adicional con el defecto; corrige solo el cuerpo del método y repite. Entrega tabla comparativa y explicación del caso interior que detecta el fallo. Aceptación: se conservan montaje, textos y botón; la traza comprueba 4, 3, 2, 1 y 0 y el clic adicional ignorado, no solo que se llegue a cero.

[Pistas graduales](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), tipo de entorno y ayuda.

- **24 h:** señal de valor 5, dos clics que restan uno. Indica cuál es el valor visible final y cómo lo lees en la plantilla.
- **7 días:** cartel «Agua», pestaña «Visita», cantidad 0 y un botón que suma uno. Solo permite sumar cuando la cantidad sea distinta de 2. Escribe la expresión disabled y predice tres clics, conservando título de pestaña.
- **30 días:** inicio 6; método reduce usando set(5). Después de dos clics, compara intención y estado real; repara únicamente esa instrucción para poder llegar a cero con clics sucesivos y conserva el bloqueo en cero.

[Rectifica tus repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-03). El repaso acumulativo se activa al cerrar 04.

**Fuentes primarias:** [señales](https://angular.dev/guide/signals), [enlace de datos](https://angular.dev/guide/templates/binding), [eventos](https://angular.dev/guide/templates/event-listeners), consultadas 29/12/2026. **Evidencia:** revisión documental y modelo lógico; no ejecución de Angular ni observación pedagógica.

[Continúa al capítulo 04 →](04-condiciones-listas-e-identidad.md)
