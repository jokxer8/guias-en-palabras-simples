# 09 · Ciclo de vida, limpieza y resize

[← Capítulo 08](08-servicios-e-inyeccion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 10](10-rutas-navegacion-y-paginas-hijas.md)

Una sala muestra el ancho disponible para ubicar sillas. Cuando cierras su panel, la pantalla desaparece. Pero si el panel sigue escuchando cambios de tamaño, continúa trabajando aunque ya no exista en la vista. Hoy aprenderás a iniciar y detener ese trabajo.

**Capacidad:** dibujar el ciclo de creación, actualización y destrucción, y contrastar que una escucha deja de actuar al cerrar un panel. **Requisitos:** [señales y eventos](03-estado-datos-y-eventos.md), [condiciones](04-condiciones-listas-e-identidad.md), [componentes](05-comunica-componentes-con-entradas-y-salidas.md). [Laboratorio opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

En el capítulo 04, una condición podía quitar una etiqueta. Si esa etiqueta es un componente controlado por Angular, quitarla destruye esa instancia; abrir de nuevo crea otra. Ocultarla solo con CSS no implica destrucción. El ciclo de vida es la sucesión de momentos desde crear hasta destruir.

- `ngOnInit()` y `ngOnDestroy()` son métodos con nombres reconocidos por Angular: el primero se llama una vez al iniciar cada instancia tras inicializar sus entradas; el segundo, antes de destruirla. No se llaman manualmente desde los botones. También existe `ngOnChanges` para cambios de entradas y `ngAfterViewInit` tras preparar la vista; no necesitamos esos métodos para escuchar la ventana.
- En un navegador, `window` representa la ventana y `innerWidth` informa su ancho interior en píxeles CSS. El evento `resize` avisa de cambios de tamaño de la ventana, no de cada elemento. Para un diseño puramente visual normalmente basta CSS; una escucha sirve cuando la aplicación necesita calcular o mostrar un dato.
- `actualizar = () => { ... }` guarda una función flecha en una propiedad. Recuerda la flecha del [filtro](07-pipes-filtros-y-ordenamiento.md): paréntesis vacíos indican que no recibe argumentos; llaves delimitan acciones. Conserva el `this` de la instancia. `this.actualizar` pasa la función sin ejecutarla; `this.actualizar()` la llama ahora. Son operaciones distintas.
- `window.addEventListener('resize', this.actualizar)` registra la función; `removeEventListener` usa el mismo tipo de evento y referencia para retirarla (aquí ambos usan captura por defecto). Otra flecha de aspecto idéntico es otro objeto función.
- `!` invierte verdadero y falso; permite alternar visible con set, como en el capítulo 06.
- `console.log(...)` muestra diagnóstico en la consola de herramientas del navegador, no en la plantilla. Las comas separan argumentos; abre la consola antes de empezar y limpia registros previos. El método set de la señal cambia su valor y Angular actualiza la lectura.

![Inicio, cambios y retirada de una escucha](../assets/mapa-09.svg)

## Abre y cierra el panel

Usa el entorno de cliente en navegador del capítulo 01, con anfitrión app-root. No uses este código de ventana directamente en renderizado de servidor: allí window puede no existir. Primero escribe la parte que registra y retira la escucha; luego monta el padre con una condición. Predice qué mensajes aparecen al abrir, cambiar el tamaño, cerrar y volver a abrir.

```typescript
import { Component, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-medidor', standalone: true,
  template: `<p>Ancho: {{ ancho() }} px</p>`
})
export class Medidor {
  ancho = signal(0);
  actualizar = () => {
    this.ancho.set(window.innerWidth);
    console.log('Medición', this.ancho());
  };
  ngOnInit() {
    this.actualizar();
    window.addEventListener('resize', this.actualizar);
  }
  ngOnDestroy() {
    window.removeEventListener('resize', this.actualizar);
    console.log('Panel retirado');
  }
}

@Component({
  selector: 'app-root', standalone: true, imports: [Medidor],
  template: `<button type="button" (click)="visible.set(!visible())">Alternar panel</button>
@if (visible()) { <app-medidor></app-medidor> }`
})
export class Sala {
  visible = signal(false);
}
bootstrapApplication(Sala);
```

Con el panel inicialmente cerrado no hay instancia. Registra una sesión controlada: abre, cambia el ancho (puedes usar el modo adaptable de las herramientas del navegador), cierra, vuelve a cambiarlo, abre otra vez. Un arrastre físico puede producir varios eventos, así que cuenta el comportamiento por evento y no prometas un único mensaje por arrastre.

<details>
<summary>Después de predecir: compara</summary>

Para un evento por cambio y anchos interiores 800, 640 y 900: abrir a 800 muestra Medición 800; evento a 640 muestra Medición 640; cerrar muestra Panel retirado; evento a 900 no produce Medición; abrir otra vez muestra Medición 900. Un evento posterior produce una sola medición de la instancia nueva. Si solo puedes leer, dibuja esta traza y etiqueta como prevista, no como ejecución.

</details>

## Diagnóstico

Si ves Medición después de cerrar, confirma que el componente realmente se destruyó mediante la condición y que retiraste la referencia original. Si ves dos mediciones por evento al reabrir, una instancia anterior pudo quedar escuchando. Si no ves nada al abrir, distingue llamada inicial de registro: añadir la escucha no dispara por sí mismo un evento. Para una ventana distinta del navegador, o métodos de vista/recursos de mayor complejidad, consulta la documentación en vez de trasladar esta receta sin revisar.

## Prácticas independientes

- **Fácil · Mesa de lectura:** panel igual al esquema, pero llamado Mesa y con texto «Espacio». Traza apertura a 700, evento a 620, cierre y evento a 900. Entrega clase, montaje condicional y registro previsto o real. Aceptación: actualización inicial y posterior, limpieza con misma referencia y ninguna medición cerrada.
- **Intermedia · Aviso de sala:** cambia el cálculo del medidor para mostrar una señal booleana `estrecha` (inicia false), calculada con `window.innerWidth < 600`; usa @if para escribir «Estrecha» o «Amplia». Traza apertura a 600, eventos 599 y 601, cierre, evento 500 y reapertura a 500. Entrega código y prueba de frontera; aceptación: igualdad no se confunde con menor, no escucha cerrada, reapertura lee tamaño real.
- **Difícil · Panel fantasma:** un colega mantiene el código Medidor pero reemplaza su limpieza por `window.removeEventListener('resize', () => this.actualizar());`. Explica por qué no retira la escucha. Corrige sin desplazar el registro a un clic; entrega defecto, arreglo y traza de abrir a 750, cerrar, evento a 500, reabrir, evento a 700. Aceptación: se distingue identidad de apariencia de función; no hay medición de panel retirado ni duplicación.

[Pistas graduales](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.
- **24 h:** panel inicia abierto a 960, cambia a 810, cierra, cambia a 750. Escribe mediciones y retirada.
- **7 días:** umbral estricto 500, panel abierto desde 510; eventos 500,499 y 501. Escribe estado en cada momento; cierra y cambia a 420.
- **30 días:** se omitió ngOnDestroy y se abre/cierra dos veces antes de un evento; al final está cerrado. Explica mediciones del defecto y prueba que la reparación las evita.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-09).

**Fuentes primarias:** [ciclo de vida Angular](https://angular.dev/guide/components/lifecycle), [evento resize](https://developer.mozilla.org/en-US/docs/Web/API/Window/resize_event), [retirada de escucha](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/removeEventListener), consultadas 01/01/2027. **Verificación:** [contrastes aislados](../verificacion/README.md), sin ejecución Angular ni DOM.

[Anterior: 08](08-servicios-e-inyeccion.md) · [Siguiente: 10](10-rutas-navegacion-y-paginas-hijas.md)
