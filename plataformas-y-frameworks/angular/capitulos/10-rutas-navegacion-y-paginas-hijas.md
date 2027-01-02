# 10 · Rutas, navegación y páginas hijas

[← Capítulo 09](09-ciclo-de-vida-limpieza-y-resize.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 11](11-guards-resolvers-y-carga-diferida.md)

Un centro de visitas tiene una entrada y una sala de exposición. La sala puede mostrar a su vez un mapa o un horario. Si la persona cambia de página quiere volver atrás sin perder la dirección. Angular puede relacionar esas direcciones con componentes en una sola aplicación.

**Capacidad:** relacionar dirección, componente padre y página hija; detectar una configuración o vínculo que dirige a otra pantalla. **Requisitos:** [componentes](02-componentes-plantillas-y-estilos.md), [composición](05-comunica-componentes-con-entradas-y-salidas.md) y [ciclo de vida](09-ciclo-de-vida-limpieza-y-resize.md). [Laboratorio opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

Antes mostrábamos u ocultábamos componentes mediante condiciones. Eso no modifica por sí mismo la dirección del navegador. La ruta asocia una parte de la URL (dirección) con una vista. Por ejemplo: /sala/mapa contiene dos segmentos separados por la barra. Una ruta hija se dibuja dentro de la vista de su padre.

- `Routes` es un tipo de Angular para una lista de configuraciones. Cada objeto contiene `path` (segmento sin barra inicial) y `component` (clase a mostrar, sin comillas). `children: [ ... ]` anida rutas relativas al padre. Un path vacío representa ningún segmento adicional.
- `RouterOutlet`, importado por el componente que lo usa, habilita la etiqueta `<router-outlet></router-outlet>`: marca dónde dibuja Angular el componente activado. El padre de rutas hijas necesita su propia salida además de la raíz.
- `RouterLink` permite enlazar con una etiqueta HTML `<a>` (enlace navegable por teclado). `routerLink="/sala/mapa"` especifica una dirección absoluta dentro de la aplicación; la barra inicial indica partida desde la raíz. Usa enlaces con texto que describa su destino.
- `redirectTo` cambia una coincidencia a otra ruta. `pathMatch: 'full'` exige coincidencia entera; evita que un path vacío redirija también otras direcciones. `path: '**'` coincide con rutas no reconocidas, por eso va al final. El orden importa: Angular toma la primera coincidencia utilizable.
- `bootstrapApplication(Raiz, { providers: [provideRouter(rutas)] })` inicia la raíz con configuración para el enrutador. Segundo argumento tras la coma aporta opciones; providers indica proveedores a nivel aplicación como en 08.
- `<nav>` agrupa enlaces; `<main>` contiene el contenido principal. Una ruta no es autenticación ni autorización. No contiene credenciales.

![Raíz, padre y página hija](../assets/mapa-10.svg)

## Construye el centro de visitas

En el laboratorio de navegador del capítulo 01 conserva app-root. Crea las cuatro vistas simples, luego la vista padre con su salida y vínculos; finalmente la lista de rutas y la raíz. Antes de iniciar, anota qué URL y encabezados esperas al entrar en /, pulsar Sala, Horario, volver atrás y entrar en /equivocada.

```typescript
import { Component } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';
import { Routes, RouterOutlet, RouterLink, provideRouter } from '@angular/router';

@Component({ standalone: true, template: '<h2>Entrada</h2>' })
export class Entrada {}
@Component({ standalone: true, template: '<p>Mapa de la sala</p>' })
export class Mapa {}
@Component({ standalone: true, template: '<p>Horario de la sala</p>' })
export class Horario {}
@Component({ standalone: true, template: '<h2>Página no encontrada</h2>' })
export class NoEncontrada {}
@Component({
  standalone: true, imports: [RouterLink, RouterOutlet],
  template: `<h2>Exposición</h2>
<nav><a routerLink="/sala/mapa">Mapa</a> · <a routerLink="/sala/horario">Horario</a></nav>
<router-outlet></router-outlet>`
})
export class Exposicion {}

const rutas: Routes = [
  { path: '', component: Entrada, pathMatch: 'full' },
  { path: 'sala', component: Exposicion, children: [
    { path: '', redirectTo: 'mapa', pathMatch: 'full' },
    { path: 'mapa', component: Mapa },
    { path: 'horario', component: Horario }
  ] },
  { path: '**', component: NoEncontrada }
];

@Component({
  selector: 'app-root', standalone: true, imports: [RouterLink, RouterOutlet],
  template: `<h1>Centro de visitas</h1>
<nav><a routerLink="/">Entrada</a> · <a routerLink="/sala">Sala</a></nav>
<main><router-outlet></router-outlet></main>`
})
export class Raiz {}
bootstrapApplication(Raiz, { providers: [provideRouter(rutas)] });
```

<details>
<summary>Después de predecir: compara</summary>

En / aparece Centro de visitas y Entrada. El enlace Sala navega a /sala y redirige a /sala/mapa: Exposición y Mapa de la sala se muestran juntos. Horario navega a /sala/horario conservando Exposición, pero cambia la página hija. Volver atrás tras esa navegación devuelve /sala/mapa. /equivocada muestra Página no encontrada dentro de la raíz. El encabezado principal persiste. Si la aplicación usa un laboratorio con URL propia, conserva su dirección base al probar rutas.

</details>

## Diagnóstico

Si cambia la URL pero no aparece la hija, revisa la salida de Exposicion y su import. Si todos los destinos muestran Página no encontrada, inspecciona el orden de la ruta comodín. Si /sala/horario termina en mapa, revisa el valor de pathMatch del hijo vacío (una redirección de prefijo puede capturar un destino que no querías). Si recargar una URL profunda devuelve un error del servidor antes de que Angular arranque, distingue el servidor de la opción de enrutamiento; el entorno de desarrollo normalmente permite regresar al documento inicial, un despliegue requiere configuración adecuada que aquí no cambiamos.

## Prácticas independientes

- **Fácil · Agenda:** desde el ejemplo cambia la ruta padre sala a agenda, la hija mapa a hoy y horario a semana. Cambia textos de las vistas y enlaces; conserva la entrada y el hijo vacío con redirección relativa a hoy. Entrega tabla y navegación /, /agenda, /agenda/semana y /otra. Aceptación: URL coherente, padre y hoja correctos, comodín al final.
- **Intermedia · Taller:** padre taller; hijas materiales y tareas, predeterminada tareas. Crea los componentes con texto correspondiente y enlaces absolutos. Entrega configuraciones, plantilla padre y tabla de /taller, /taller/materiales, /taller/tareas y un retroceso después de pulsar Tareas desde Materiales. Aceptación: solo el vacío redirige, cada hija tiene salida dentro del padre y retroceso coherente.
- **Difícil · Exposición sin mapa:** recibe el ejemplo con estos dos cambios: elimina `<router-outlet></router-outlet>` de Exposicion (mantén el de Raiz); su ruta comodín pasa al primer lugar de rutas. Repara ambos. Entrega tabla con /, /sala/horario y /desconocida y explica qué observa con cada defecto aislado. Aceptación: se distingue orden de coincidencia y lugar de renderizado; no basta con entrar en la página inicial.

[Pistas graduales](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.
- **24 h:** con el ejemplo, traza /sala y /sala/horario, separa URL solicitada y final, padre e hija.
- **7 días:** sustituye el hijo predeterminado por horario; contrasta /sala, /sala/mapa y /sala/horario.
- **30 días:** un vínculo de Horario apunta a /horario en lugar de /sala/horario. Con la ruta original predice la salida, corrige y prueba ambas direcciones.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-10).

**Fuentes primarias:** [rutas](https://angular.dev/guide/routing/define-routes), [navegar](https://angular.dev/guide/routing/navigate-to-routes), [redirecciones](https://angular.dev/guide/routing/redirecting-routes), consultadas 01/01/2027. **Verificación:** [modelo y contraste aislado](../verificacion/README.md), no ejecución de Angular, navegador o servidor.

[Anterior: 09](09-ciclo-de-vida-limpieza-y-resize.md) · [Siguiente: 11](11-guards-resolvers-y-carga-diferida.md)

[Siguiente: capítulo 11](11-guards-resolvers-y-carga-diferida.md)
