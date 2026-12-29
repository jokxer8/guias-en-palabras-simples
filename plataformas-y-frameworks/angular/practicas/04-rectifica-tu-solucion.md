# 04 · Rectifica tu solución

[Capítulo](../capitulos/04-condiciones-listas-e-identidad.md) · [Pistas](04-pistas.md)

Consulta tras el intento. Los modelos conservan imports, anfitrión y arranque del capítulo; no son archivos completos.

## Fácil · Libretas

```typescript
libretas = signal<{id: number; nombre: string}[]>([]);
cargar() { this.libretas.set([{id: 9, nombre: 'Rayada'}]); }
vaciar() { this.libretas.set([]); }
```

```html
<button type="button" (click)="cargar()">Cargar</button>
<button type="button" (click)="vaciar()">Vaciar</button>
@if (libretas().length === 0) { <p>Sin libretas</p> }
@else { <ul>@for (item of libretas(); track item.id) { <li>{{ item.id }}: {{ item.nombre }}</li> }</ul> }
```

Vacío: aviso y ninguna fila. Carga: clave 9, fila 9: Rayada, sin aviso. Vaciar: vuelve el aviso. Si aparece aviso con un elemento, comprueba que comparas length con cero, no con uno, y repite ambos tamaños. Otro texto inequívoco de vacío es válido. Reintenta con id 3 «Lisa».

## Intermedia · Estantes

```typescript
estantes = signal<{id: number; nombre: string}[]>([]);
cargar() { this.estantes.set([{id: 6, nombre: 'Bolígrafos'}, {id: 2, nombre: 'Bolígrafos'}]); }
invertir() { this.estantes.set([{id: 2, nombre: 'Bolígrafos'}, {id: 6, nombre: 'Bolígrafos'}]); }
renombrar() { this.estantes.set([{id: 2, nombre: 'Bolígrafos'}, {id: 6, nombre: 'Plumas'}]); }
```

```html
<button type="button" (click)="cargar()">Cargar</button>
<button type="button" (click)="invertir()">Invertir</button>
<button type="button" (click)="renombrar()">Renombrar</button>
<ul>@for (item of estantes(); track item.id) { <li>{{ item.id }}: {{ item.nombre }}</li> }</ul>
```

| Acción | Claves en orden | Textos en orden |
|---|---|---|
| Cargar | 6,2 | Bolígrafos, Bolígrafos |
| Invertir | 2,6 | Bolígrafos, Bolígrafos |
| Renombrar | 2,6 | Bolígrafos, Plumas |

Rastrear por nombre no produce claves únicas en los dos primeros estados. Rastrear por posición conserva las claves 0,1 pero asocia registros diferentes tras invertir; la coincidencia visual no demuestra identidad. Usa item.id y comprueba unicidad y permanencia. Otro nombre de variable es válido, otra clave solo si es única y estable bajo ambos cambios. Reintenta con 11 y 4, nombre inicial «Gomas».

## Difícil · Diagnóstico

Corrige `length === 1` a `length === 0` y `track $index` a `track caja.id`. 

| Datos | Aviso defectuoso | Aviso corregido | Claves correctas |
|---|---|---|---|
| [] | no | sí | ninguna |
| [5] | sí | no | 5 |
| [5,3] | no | no | 5,3 |
| [3,5] | no | no | 3,5 |

Con track por posición las últimas claves son 0,1 en ambos estados, aunque la caja del ID 5 pasó de posición 0 a 1. Al haber nombres iguales no se distinguen sin mostrar el ID; el criterio pide ambas cosas. Corrige y verifica todas las filas; cambiar solo la condición no repara identidad. Repite con IDs 10, 13 y después 13, 10.

