# 07 · Pipes, filtros y ordenamiento sin mutaciones

[← Capítulo 06](06-directivas-host-y-accesibilidad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 08](08-servicios-e-inyeccion.md)

Un listado de talleres debe mostrar nombres en mayúsculas, ocultar los que no tienen cupos y ordenar los restantes. La pantalla cambia, pero el orden de llegada y los datos originales deben permanecer para otro informe.

**Capacidad:** distinguir presentación, selección y orden; ordenar sin alterar el arreglo original. **Requisitos:** [listas e ID estable](04-condiciones-listas-e-identidad.md), [señales](03-estado-datos-y-eventos.md). [Laboratorio opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

Una pipe transforma un valor para presentarlo. En una interpolación, {{ nombre | uppercase }} usa la barra vertical como operador de Angular: muestra mayúsculas, no asigna al nombre. Importa UpperCasePipe desde @angular/common y declárala en imports del componente. No confundas esa barra con operadores JavaScript.

Filtrar decide qué filas aparecen; ordenar decide su posición. Usa estos métodos en TypeScript:
- `lista.filter(t => t.cupos >= minimo)`: filter devuelve un arreglo nuevo de las filas que cumplen la condición. La flecha => define una función corta: recibe t y devuelve el resultado de la comparación. >= incluye el límite.
- `copia.sort((a, b) => a.cupos - b.cupos)`: sort modifica el arreglo receptor. Al comparar a y b, negativo coloca a antes, positivo al revés, cero señala empate. La resta ordena los números por valor.
- `a.cupos - b.cupos || a.id - b.id`: || usa la segunda resta cuando la primera resulta cero; así resuelve empates por id ascendente.
- `[...lista]` crea una copia superficial; los tres puntos expanden las filas dentro de un arreglo nuevo. No clona los objetos internos. Aquí movemos filas, no escribimos sus propiedades.
- computed crea una señal derivada. computed(() => expresión) recibe una función sin parámetros que devuelve la vista. Lee otras señales para calcular; no modifica la fuente. Recuerda () al leer la señal.

![Fuente, selección y presentación](../assets/mapa-07.svg)

## Construye el listado

En src/main.ts conserva el anfitrión app-root. Define primero vista; Taller[] es un arreglo de registros Taller. Predice IDs, nombres mostrados y orden de fuente para límites 2, 0 y 11.

```typescript
import { Component, computed, signal } from '@angular/core';
import { UpperCasePipe } from '@angular/common';
import { bootstrapApplication } from '@angular/platform-browser';
type Taller = { id: number; nombre: string; cupos: number };
function vista(lista: Taller[], minimo: number) {
  return lista.filter(t => t.cupos >= minimo)
    .sort((a,b) => a.cupos - b.cupos || a.id - b.id);
}
@Component({
  selector: 'app-root', standalone: true, imports: [UpperCasePipe],
  template: `<h1>Talleres</h1>
<button type="button" (click)="minimo.set(0)">Todos</button>
<button type="button" (click)="minimo.set(2)">Desde dos</button>
<button type="button" (click)="minimo.set(11)">Desde once</button>
@if (visibles().length === 0) { <p>No hay talleres</p> }
@else { <ul>@for (t of visibles(); track t.id) {
<li>{{ t.id }} · {{ t.nombre | uppercase }} · {{ t.cupos }}</li>
}</ul> }`
})
export class Cartel {
  talleres = signal<Taller[]>([
    {id: 9, nombre: 'barro', cupos: 2},
    {id: 3, nombre: 'papel', cupos: 10},
    {id: 2, nombre: 'tinta', cupos: 2},
    {id: 7, nombre: 'hilo', cupos: 0}
  ]);
  minimo = signal(2);
  visibles = computed(() => vista(this.talleres(), this.minimo()));
}
bootstrapApplication(Cartel);
```

<details>
<summary>Después de predecir: compara</summary>

Desde 2: IDs 2,9,3; TINTA, BARRO, PAPEL. Desde 0: 7,2,9,3; desde 11: aviso, lista vacía. La fuente conserva 9,3,2,7 y sus nombres. Invierte la segunda resta: cambia el desempate; restaura el criterio.

</details>

### Diagnóstico

Si falta una fila justo en el límite, compara > con >=. Si diez aparece antes de dos, comprueba el comparador numérico. Si cambia el orden de recepción, localiza el receptor de sort: crea copia o filtra antes. Si la vista queda desactualizada, revisa que computed lea la señal y que los cambios de fuente reemplacen su referencia mediante set; no edites por debajo un objeto. Las pipes puras reaccionan a cambios de valor primitivo o referencia, no garantizan detectar mutaciones internas.

## Prácticas independientes

- **Fácil · Huerto:** fuente (id 6, 'menta', 1), (4, 'albahaca', 0), (8, 'tomillo', 3); campos id, nombre, cupos. Usa el componente del ejemplo, cambia datos y límite. Entrega función y plantilla, traza para límites 1 y 4. Aceptación: incluye límite, aviso si vacío, nombres originales intactos.
- **Intermedia · Biblioteca:** datos (13,'atlas',10), (9,'mapa',2), (1,'mapa',2), (5,'globo',0). Entrega función y plantilla con track; prueba límites 0, 2 y 11, orden ascendente por cupos y desempate id. Aceptación: números comparados numéricamente, empates invertidos resueltos, fuente intacta, IDs distintos aunque coincidan nombres.
- **Difícil · Horario:** fuente (6,'cine',10),(5,'foto',2),(3,'foto',2). La función defectuosa devuelve `lista.sort((a,b) => a.cupos-b.cupos).filter(t => t.cupos > minimo)`. Repara tres defectos y prueba límites 2 y 10; entrega función y evidencias de orden original, inclusión del límite, desempate. Explica por qué probar solo 0 no discrimina el límite interior. Aceptación: las tres reglas y fuente conservada.

[Pistas graduales](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.
- **24 h:** (8,'coco',2),(1,'arroz',0), límite 2. Predice vista, nombre mostrado, fuente.
- **7 días:** (9,'A',5),(2,'A',5),(4,'B',1), límite 1. Predice claves y fuente.
- **30 días:** la función usa lista.sort((a,b) => a.cupos-b.cupos), con (7,'C',8),(3,'A',2). El informe requiere orden de llegada. Repara sin filtrar y verifica ambas listas.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-07). Evaluación M2 al cerrar 08.

**Fuentes primarias:** [pipes](https://angular.dev/guide/templates/pipes), [señales](https://angular.dev/guide/signals), [sort](https://tc39.es/ecma262/#sec-array.prototype.sort), consultadas 31/12/2026. **Verificación:** [contraste JS de lógica aislada](../verificacion/README.md); Angular, TypeScript y observación pendientes.

[Continúa con el capítulo 08](08-servicios-e-inyeccion.md).
