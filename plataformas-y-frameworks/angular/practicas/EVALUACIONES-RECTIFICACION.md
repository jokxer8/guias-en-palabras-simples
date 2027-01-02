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

<a id="modulo-2"></a>
## Módulo 2

[Encargo](EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Retorno 08](../capitulos/08-servicios-e-inyeccion.md) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos).

Modelo por piezas, conservando las declaraciones, imports y anfitrión de los capítulos enlazados:

1. En [05](../capitulos/05-comunica-componentes-con-entradas-y-salidas.md), ajusta valores iniciales a Arcilla y Papel, cambia segunda entrada a Tinta; emite la lectura actual y recibe $event. Tras primer clic: Arcilla; tras cambiar entrada: Arcilla sigue; segundo clic: Tinta. Una emisión fija Papel falla recién al segundo clic.
2. En [06](../capitulos/06-directivas-host-y-accesibilidad.md), aplica appFavorito al botón nativo, enlace a signal(false), host clase y atributo por lectura de entrada. La traza es false/ausente/false → true/presente/true → false/ausente/false. Nombre Favorito constante. Un atributo true fijo resulta incorrecto en inicio y tercer momento; recupera condicional. Tab, Enter y Espacio requieren navegador real para acreditarlos.
3. En [07](../capitulos/07-pipes-filtros-y-ordenamiento.md), conserva vista(), registra nuevos datos y mínimo. Límite 2: IDs 1,6,8; 11: aviso y sin filas. Fuente 8,6,1,4. Comparador sin desempate produce 6,1,8; sort directo cambia fuente y >2 omite 1 y 6. Repara con filter inclusivo y comparador doble numérico; track con ID, nunca nombre. Cualquier alternativa que preserve fuente, desempate y límites es válida.
4. En [08](../capitulos/08-servicios-e-inyeccion.md), conserva el servicio raíz sin proveedores locales, adapta la guarda:

```typescript
usar() {
  if (this.fichas() >= 2) {
    this.fichas.set(this.fichas() - 2);
  }
}
```

Botón disabled si restantes < 2. Ambos 3,1,1,1 durante los intentos, desde exacto 2 ambos 2,0,0. Si >2, falla en igualdad; si >0, se llega a -1; con proveedor local el segundo sigue viendo 3. Repara cada uno y verifica por separado.

**Recuperación:** 24 h: Hilo al segundo clic; ambos saldos 2,1,0. 7 días: visible 1,2,9, fuente 9,2,1; favorito false después del clic, clase ausente y atributo false. 30 días: con proveedor local hay gasto duplicable y vistas divergentes; sort sobre el original produce 1,9 y pierde orden 9,1. Usa el servicio raíz y copia; desde 2 con gasto de dos, ambos 2,0,0, original intacto; botón false sin clase, atributo false y segundo estado true tras activación.

Reintenta con dos tarjetas «Café»/«Té» y cambio a «Agua», lista (8,'M',3),(2,'M',3),(9,'N',12), mínimo 3, saldo 4 y gasto dos; exige las mismas capacidades. Los modelos son documentales; sin Angular o navegador, la parte técnica sigue pendiente. Registra la ayuda y vuelve al cierre.

<a id="modulo-3"></a>
## Módulo 3

[Encargo](EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Retorno al cierre](../capitulos/11-guards-resolvers-y-carga-diferida.md).

Listeners 1,1,0,0,1; /sala conduce a /sala/mapa con padre Sala e hija Mapa, /sala/horario mantiene padre e hija Horario, /otra muestra error. Con 1 no se activa mapa ni resolver, 2 y 3 sí y se obtiene Mapa disponible. El mutante sin limpieza deja listener activo al cerrar, el comodín primero captura rutas reconocidas y >2 rechaza el caso frontera. Retira el mismo listener, mueve comodín al final y devuelve >=2; comprueba también servidor.

**Recuperación:** 0→1→0; 0 no, 1 sí. /sala/horario y /sala/mapa. Repara >=4 y quita listener al cerrar; 3 no, 4 y 5 sí; 1→0.

Registra las ayudas usadas y repite los casos de recuperación. [Refuerzo](../capitulos/09-ciclo-de-vida-limpieza-y-resize.md) · [Continúa 12](../capitulos/12-formularios-dirigidos-por-plantilla.md). Modelo documental, sin ejecución del framework.
