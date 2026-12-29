# 03 · Rectifica tu solución

[Capítulo](../capitulos/03-estado-datos-y-eventos.md) · [Pistas](03-pistas.md)

Consulta tras intentar. Fragmentos para sustituir la clase y template del ejemplo; se conservan imports, selector y arranque con nombre de clase correspondiente.

## Fácil · Fichas

```typescript
fichas = signal(2);
entregar() {
  this.fichas.set(this.fichas() - 1);
}
```

`<p>Fichas: {{ fichas() }}</p><button type="button" (click)="entregar()" [disabled]="fichas() === 0">Entregar</button>`

La cantidad 2→1→0→0 responde a dos clics aceptados y uno deshabilitado; solo con cero se impide. Si set recibe 1 fijo el segundo clic no decrementará; lee y resta, repite los tres. Un nombre distinto es válido si coincide en método y evento. Reintenta con tres fichas y cuatro clics.

## Intermedia · Pegatinas

```typescript
total = signal(1);
anadir() {
  this.total.set(this.total() + 1);
}
retirar() {
  this.total.set(this.total() - 1);
}
```

```html
<p>Total: {{ total() }}</p>
<button type="button" (click)="anadir()">Añadir</button>
<button type="button" (click)="retirar()" [disabled]="total() === 0">Retirar</button>
```

Traza de cantidades: 1 inicial, 0, 0, 1, 2, 1. Añadir sigue habilitado siempre; Retirar queda bloqueado solo en los dos estados 0. Si bloqueas ambos botones no puedes salir del vacío; elimina únicamente disabled de Añadir y repite desde 0. Un orden de botones distinto es válido. Reintenta desde 2 con Retirar, Retirar, Añadir.

## Difícil · Cartel de pases

Desde 4 el método defectuoso guarda 1 en cada clic: 4→1→1→1→1→1 (nunca llega a cero). Correcto:

`this.pases.set(this.pases() - 1);`

Resultado 4→3→2→1→0→0 (último clic bloqueado). El primer 3 distingue inmediatamente ambas reglas; comprobar únicamente 1 sería insuficiente. Cambiar los textos no repara el estado. Conserva condición y revisa cada clic, no llamadas directas al método. Reintenta con 5 y seis clics. Cambiar el nombre del método no es necesario y no se acepta como reparación del cálculo.

