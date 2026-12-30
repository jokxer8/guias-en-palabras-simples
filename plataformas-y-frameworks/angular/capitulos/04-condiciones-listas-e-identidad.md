# 04 · Condiciones, listas e identidad estable

[← Capítulo 03](03-estado-datos-y-eventos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 05 · Comunicación entre componentes](05-comunica-componentes-con-entradas-y-salidas.md)

Una sala muestra en pantalla los materiales disponibles. Dos cajas pueden llamarse «Mapas» aunque pertenezcan a estantes distintos. Si cambia el orden, la identidad de cada caja debe seguir siendo la misma. Y si no hay cajas, conviene mostrar un aviso comprensible.

**Capacidad:** distinguir vacío de datos, renderizar una lista y conservar identidad con un ID estable aunque cambie su posición. **Requisitos:** [montaje](01-que-es-angular-y-primera-app.md), [plantilla](02-componentes-plantillas-y-estilos.md), [señales y eventos](03-estado-datos-y-eventos.md) y [preparación](../PREPARA-TU-ENTORNO.md). Puedes trabajar por traza o ejecutar con Angular compatible.

**Recupera:** qué hace set? Qué significa leer una señal con paréntesis? Qué hacen las dobles llaves en una plantilla?

## Aprende cada pieza

Una lista o arreglo agrupa elementos entre corchetes y los separa con comas. `['A', 'B']` contiene dos textos; `[]` está vacío. Un registro agrupa datos de una pieza: `{id: 7, nombre: 'Mapas'}`. Dos puntos separan nombre de propiedad y valor y la coma separa propiedades; el punto permite consultar `caja.nombre`. El ID es un identificador que distingue registros, no la posición ni necesariamente un nombre único. En esta práctica el ID es un número único que no cambia por reordenar.

Para enseñar a TypeScript qué datos espera la señal, usamos `signal<{id: number; nombre: string}[]>([])`. Lee las capas: entre llaves describimos forma del registro, number es número y string es texto, el punto y coma separa los tipos de campos; los corchetes después de la llave indican arreglo de ese tipo; los signos menor/mayor rodean la información de tipo para signal, no comparan cantidades; los paréntesis reciben el valor inicial vacío. Esto es preparación auxiliar: no necesitas crear nuevos tipos para la práctica. Cuando cargas otra lista con set, reemplazas el arreglo, no modificas sus elementos por detrás.

En una plantilla, `@if (cajas().length === 0) { ... } @else { ... }` elige qué bloque mostrar según una expresión; length devuelve la cantidad de elementos. Los signos de arroba introducen las instrucciones de control de Angular y llaves agrupan el HTML. `@for (caja of cajas(); track caja.id) { ... }` repite el contenido de las llaves una vez por registro; caja es el nombre de cada elemento temporal, of recorre la lista y el punto y coma separa el recorrido de la expresión track que identifica cada elemento entre cambios. La posición cambia al reordenar; el ID de un registro permanece. Track ayuda a Angular a asociar los nodos de la vista con los datos; no ordena, no filtra ni elimina elementos duplicados. Para una lista cambiante evita identificar por posición (`$index`, índice del elemento que empieza en cero) o por un nombre que puede repetirse. Usamos `<ul>` para agrupar una lista sin orden numérico y `<li>` para cada elemento.

![Vacío, lista y claves estables](../assets/mapa-04.svg)

## Construye la vista de cajas

En src/main.ts conserva app-root y arranque del proyecto de práctica. Empieza con señal y condición de vacío; añade el bloque de lista, luego cada método. Antes de revelar resultados, predice el aviso inicial, las filas tras cargar, el orden tras invertir y qué ocurrió con los identificadores. Los botones sustituyen toda la lista por datos ficticios definidos; aquí no hay ordenamiento automático ni almacenamiento.

```typescript
import { Component, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `<h1>Cajas disponibles</h1>
<button type="button" (click)="cargar()">Cargar</button>
<button type="button" (click)="invertir()">Lista invertida</button>
<button type="button" (click)="vaciar()">Vaciar</button>
@if (cajas().length === 0) {
  <p>Sin cajas</p>
} @else {
  <ul>
    @for (caja of cajas(); track caja.id) {
      <li>{{ caja.id }}: {{ caja.nombre }}</li>
    }
  </ul>
}`
})
export class Cajas {
  cajas = signal<{id: number; nombre: string}[]>([]);
  cargar() {
    this.cajas.set([{id: 7, nombre: 'Mapas'}, {id: 4, nombre: 'Mapas'}]);
  }
  invertir() {
    this.cajas.set([{id: 4, nombre: 'Mapas'}, {id: 7, nombre: 'Mapas'}]);
  }
  vaciar() {
    this.cajas.set([]);
  }
}
bootstrapApplication(Cajas);
```

<details>
<summary>Después de predecir: compara</summary>

Inicial y después de Vaciar: «Sin cajas», sin lista. Cargar: dos filas 7: Mapas y 4: Mapas en ese orden. Lista invertida: 4 primero y 7 segundo, sigue habiendo dos filas. Aunque ambas se llaman Mapas, los IDs son distintos; con track caja.id, la clave 7 se asocia al mismo registro al pasar de primera a segunda posición. Los botones cargan esas listas predeterminadas independientemente del estado anterior. Cambia una caja para que tenga nombre «Reglas» sin cambiar ID: no necesita nueva identidad.

</details>

### Diagnóstico

Si aparece «Sin cajas» cuando hay dos registros, compara length con el dato que realmente controla el aviso. Si rastreas por nombre, ambos Mapas reciben la misma clave; no prometas un comportamiento visual específico bajo claves duplicadas. Un caso con nombres distintos ocultaría el problema. Corrige a ID, comprueba claves únicas y estables tras reordenar. Si track usa $index, verás tal vez el texto correcto, pero las claves se reasignan a registros distintos; eso no verifica identidad. En este ejemplo no puedes asegurar conservación de estado interno con solo observar las filas: contrasta las parejas ID/clave antes y después.

## Prácticas independientes

- **Fácil · Libretas:** lista inicial vacía, botón Cargar con un registro id 9, nombre «Rayada», y Vaciar. Escribe clase y plantilla con aviso vacío o una lista de ID/nombre. Predice vacío, carga, vacío; entrega tres estados y regla track. Aceptación: el aviso aparece exclusivamente sin elementos y la clave coincide con ID.
- **Intermedia · Estantes:** dos registros (id 6 «Bolígrafos», id 2 «Bolígrafos») cargados con un botón; otro cambia su orden a 2, 6. Añade un botón que cambia nombre de 6 a «Plumas» manteniendo el orden 2,6. Entrega código y traza de las tres listas, incluyendo claves de cada fila; comprueba que la clave de 6 continúa aun cuando cambian posición y nombre. No utilices una clave por nombre o posición.
- **Difícil · Diagnóstico:** una plantilla recorre con `@for (caja of cajas(); track $index)`, y el aviso usa `@if (cajas().length === 1)`; el encargo exige que el aviso aparezca solo en vacío y conservar identidad al cambiar el orden. Datos sucesivos preparados mediante set: [], [{id: 5, nombre: 'Papel'}], [{id: 5, nombre: 'Papel'}, {id: 3, nombre: 'Papel'}], después los mismos dos en orden inverso. Entrega correcciones limitadas a condición y track, tabla de visibilidad, claves y filas anotando defectos. Criterio: distingue vacío y singleton y justifica con claves antes/después; no basta acertar texto visible.

[Pistas graduales](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md).

## Cierra tu sesión y el primer módulo

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.

- **24 h:** lista con un registro id 12 «Reloj». Decide si corresponde aviso vacío o fila y qué clave utilizar.
- **7 días:** en la lista inicial 8 «Fotos», 1 «Fotos», invierte las posiciones, cambia después el nombre de 8 a «Planos». Predice parejas clave/nombre en cada orden.
- **30 días:** el botón Vaciar sustituye la lista por [] pero el aviso se gobierna con length === 1. Elige una comprobación que distingue fallo y corrección en cero y uno, repara y predice el comportamiento de un segundo registro.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-04). Ahora completa la [evaluación del módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) sin mirar las ayudas primero. Demuestra montaje, estado y decisión vacío/identidad; usa [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos), corrige con [rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-1) y repite antes de pasar al [capítulo 05](05-comunica-componentes-con-entradas-y-salidas.md). El reloj del repaso acumulativo empieza tras finalizar la evaluación.

**Fuentes primarias:** [control de flujo](https://angular.dev/guide/templates/control-flow), [señales](https://angular.dev/guide/signals), consultadas 29/12/2026. **Evidencia:** revisión documental y modelo lógico; Angular y observación con estudiantes pendientes.

[Continúa con el capítulo 05](05-comunica-componentes-con-entradas-y-salidas.md).
