# Rectificación · Evaluaciones Angular

<a id="modulo-1"></a>
## Módulo 1

[Encargo original](EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Retorno al capítulo 04](../capitulos/04-condiciones-listas-e-identidad.md) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos).

Modelo del anfitrión:

```html
<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Feria</title></head>
<body><app-root></app-root></body></html>
```

Modelo src/main.ts:

```typescript
import { Component, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-root', standalone: true,
  styles: 'h1 { color: navy; background-color: white; }',
  template: `<h1>Puestos</h1>
<p>Permisos: {{ permisos() }}</p>
<button type="button" (click)="usar()" [disabled]="permisos() === 0">Usar</button>
<button type="button" (click)="cargar()">Cargar</button>
<button type="button" (click)="invertir()">Cambiar orden</button>
<button type="button" (click)="vaciar()">Vaciar</button>
@if (puestos().length === 0) { <p>No hay puestos</p> }
@else { <ul>@for (puesto of puestos(); track puesto.id) { <li>{{ puesto.id }}: {{ puesto.nombre }}</li> }</ul> }`
})
export class Feria {
  permisos = signal(3);
  puestos = signal<{id: number; nombre: string}[]>([]);
  usar() { this.permisos.set(this.permisos() - 1); }
  cargar() { this.puestos.set([{id: 25, nombre: 'Arte'}, {id: 9, nombre: 'Arte'}]); }
  invertir() { this.puestos.set([{id: 9, nombre: 'Arte'}, {id: 25, nombre: 'Arte'}]); }
  vaciar() { this.puestos.set([]); }
}

bootstrapApplication(Feria);
```

La secuencia de clics Usar es 3→2→1→0→0; la lista tras inicio/carga/inversión/vaciado tiene claves [], [25,9], [9,25], []. Solo inicio/vaciado muestran aviso. Después de dos consumos queda 1 aunque cargues, inviertas y vacíes; pestaña Feria permanece. Con clave por posición (0,1) cambian las asociaciones con IDs aun si las filas visibles son correctas. Con clave por nombre (Arte,Arte) se duplican. Corrige ambos con id, verifica en ambos órdenes. Con contador que guarda una cantidad fija, el caso interior detecta el fallo; resta desde el valor actual y vuelve a verificar. Un selector distinto es aceptable si coincide exactamente con el anfitrión, y un nombre de clase distinto si coincide con bootstrapApplication.

**Recuperación:** 24 h: 2→1→0 y clave 25 permanece tras invertir; 7 días: h1 Sala, title Agenda, 1→0, clave 3 al cargar y ninguna al vaciar; 30 días: los dos nombres Café producen claves duplicadas, id 14 y 6 permanecen al invertir. La falsa transición 4→2→2 contrasta con 4→3→2; repara con lectura menos uno, conserva bloqueo y vuelve a probar hasta cero. 

[Refuerzo 03](../capitulos/03-estado-datos-y-eventos.md) · [Refuerzo 04](../capitulos/04-condiciones-listas-e-identidad.md). Reintenta el encargo con permisos 5 e IDs 16 y 2 «Sillas», invirtiendo el orden y cambiando un nombre sin cambiar su ID. No hay evidencia de ejecución Angular ni observación de estudiantes; esta clave es un modelo documental razonado.
