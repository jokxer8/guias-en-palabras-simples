# 11 · Guards, resolvers y carga diferida

[← Capítulo 10](10-rutas-navegacion-y-paginas-hijas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 12](12-formularios-dirigidos-por-plantilla.md)

Una biblioteca ofrece un catálogo abierto y una sala de lectura restringida a pases ficticios. El aviso de la interfaz puede ahorrar una navegación inútil, pero un servidor debe decidir si entrega datos.

**Capacidad observable:** Distinguir guardia de navegación, preparación de datos y carga de componente; detectar una regla que acepta un pase vencido. **Requisitos:** lectura de [capítulo anterior](10-rutas-navegacion-y-paginas-hijas.md); [preparación opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

- Una guardia (`CanActivateFn`) es una función que decide si el enrutador activa una vista. Devuelve `true` (continuar), `false` (cancelar) o una dirección de redirección (`UrlTree`). No protege datos del servidor. En esta ficha usamos solo true o false.
- `const` declara un nombre que no se reasigna; `:` introduce el tipo; `() =>` representa una función sin parámetros. `>=` compara mayor o igual, no asigna. `canActivate: [pase]` lista las guardias del destino. El ejemplo es ficticio, no autentica a nadie.
- Un resolver (`ResolveFn<string>`) prepara un dato de la ruta antes de activarla. `<string>` indica que retorna texto. `resolve: { aviso: preparar }` asigna la función a la clave aviso, sin llamarla directamente. `ActivatedRoute` permite leer datos de la ruta activa; `snapshot.data['aviso']` toma una instantánea inicial, no una suscripción a cambios.
- `loadComponent: () => import('./sala').then(m => m.Sala)` pide el archivo separado solo cuando sea necesario (la estrategia de precarga puede cambiar cuándo se descarga). El punto y la barra indican archivo relativo; `.then` recibe el módulo cargado, `m.Sala` selecciona su clase exportada. El componente debe ser standalone. No importes Sala también estáticamente en la lista de rutas.
- Para esta ficha, conserva raíz y enrutador de 10; reemplaza la lista y coloca Sala en un archivo separado. El componente Entrada ya existe; los siguientes imports son auxiliares. No hay API ni datos reales.

![Guardia antes del resolver: Pasa: prepara el dato; Cancela: no activa la vista](../assets/mapa-11.svg)

## Ejemplo progresivo

En el archivo sala.ts:
```typescript
import { Component, inject } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
@Component({ standalone: true, template: '<h2>{{ aviso }}</h2>' })
export class Sala {
  aviso = inject(ActivatedRoute).snapshot.data['aviso'];
}
```
En el archivo de rutas de 10 (conserva Entrada, Raiz y su bootstrap, amplía el import del enrutador, conservando RouterLink, RouterOutlet y provideRouter):
```typescript
import { Routes, RouterOutlet, RouterLink, provideRouter, CanActivateFn, ResolveFn } from '@angular/router';
const dias = 1;
const pase: CanActivateFn = () => dias >= 1;
const preparar: ResolveFn<string> = () => 'Sala preparada';
const rutas: Routes = [
  { path: '', component: Entrada, pathMatch: 'full' },
  { path: 'sala', canActivate: [pase], resolve: { aviso: preparar },
    loadComponent: () => import('./sala').then(m => m.Sala) }
];
```
Predice si desde / puedes ir a /sala con dias 0, 1 y 3. Anota si el dato se prepara y qué componente se pide en cada ensayo independiente.

<details>
<summary>Después de predecir: compara</summary>

Con 0 se cancela la navegación, sin resolver de esa ruta. Con 1 y 3 se activa y aparece Sala preparada. Cambiar >= a > rechaza también 1. La ruta diferencia navegación de autorización: aunque la pantalla se abra, todo dato restringido debe tener control propio del servidor.

</details>

## Diagnóstico

Si la navegación no llega, comprueba el límite de la guardia antes de revisar el texto. Si llega sin texto, comprueba que la clave del resolver coincida con snapshot. Si falla el import, revisa archivo, nombre exportado y standalone. No descargues ni habilites servicios externos.

## Prácticas independientes

### Fácil · Pasaporte ficticio

Una entrada exige al menos 2 fichas. Usa casos 1, 2 y 4; entrega la expresión y una tabla permiso/cancelación.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Intermedia · Archivo de mapas

Un destino mapa admite cupos >= 1. El resolver devuelve «Mapa listo» y el componente lee clave texto. El código defectuoso declara resolve: { titulo: preparar }. Entrega la reparación y trazas de cupos 0 y 1.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Difícil · Museo

Ruta /reserva inicialmente visible al público, guardia exige edad ficticia >= 18 y carga Reserva desde ./reserva. Una variante usa edad > 18 y component: Reserva con import estático. Entrega cambios y tabla 17,18,19; explica qué debe controlar el servidor.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

[Pistas graduales](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.

- **24 h:** con mínimo 3, casos 2,3,4; anota si se activa.
- **7 días:** una ruta hija /sala/mapa usa guardia de mínimo 1 y resolver clave aviso = Mapa listo; traza 0 y 1.
- **30 días:** dos rutas con datos privados y guardias distintas; /a tiene mínimo 2, /b mínimo 4. Para valor 3 distingue vista permitida y autorización real.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-11).

**Cierre del módulo 3:** [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3), [pistas](../practicas/EVALUACIONES-PISTAS.md#modulo-3), [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos) y [rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-3). Consulta ayudas solo después del intento; refuerza capítulos previos si falla y continúa al 12.

**Fuentes primarias:** [route-guards](https://angular.dev/guide/routing/route-guards), [data-resolvers](https://angular.dev/guide/routing/data-resolvers), [loading-strategies](https://angular.dev/guide/routing/loading-strategies). Consultadas 02/01/2027. **Verificación:** [contraste de modelos y límites](../verificacion/README.md); no acredita ejecución del framework ni aprendizaje.

[Anterior: 10](10-rutas-navegacion-y-paginas-hijas.md) · [Siguiente: 12](12-formularios-dirigidos-por-plantilla.md)
