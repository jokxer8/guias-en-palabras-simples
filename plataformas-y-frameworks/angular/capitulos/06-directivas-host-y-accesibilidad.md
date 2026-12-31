# 06 · Directivas, host y accesibilidad

[← Capítulo 05](05-comunica-componentes-con-entradas-y-salidas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 07](07-pipes-filtros-y-ordenamiento.md)

Un horario permite marcar una sesión como favorita. Queremos que se note tanto por el aspecto de su botón como al usar el teclado o un lector de pantalla. Si copiamos esa lógica en diez botones será más difícil corregirla.

**Capacidad:** aplicar una directiva de atributo en botones nativos y mantener visible y comunicable el estado, sin perder el acceso por teclado. **Requisitos:** [plantillas y estilos](02-componentes-plantillas-y-estilos.md), [señales/eventos](03-estado-datos-y-eventos.md), [entradas](05-comunica-componentes-con-entradas-y-salidas.md). Laboratorio Angular [opcional](../PREPARA-TU-ENTORNO.md).

**Recupera:** cómo cambia una señal mediante set, qué hace el clic de un botón y qué diferencia una propiedad enlazada de un evento?

## Aprende cada pieza

Una directiva de atributo agrega comportamiento o propiedades a un elemento que ya existe. A diferencia de un componente, no aporta su propia plantilla. El host es el elemento anfitrión sobre el que se aplica. En Angular moderno declaramos `@Directive({ ... })` con opciones entre llaves, parecido a @Component, pero sin template. El selector `'[appFavorito]'` (texto entre comillas, corchetes dentro del texto) significa que la directiva se aplica al elemento que tiene ese atributo; no significa crear un elemento con ese nombre.

En `<button [appFavorito]="favorito()">` los corchetes de la plantilla enlazan una entrada booleana (true/false) que la directiva define con `appFavorito = input(false)`. Importa la clase en el componente que la usa. La propiedad `host` contiene expresiones que Angular aplica al propio botón:

- `'[class.destacado]': 'appFavorito()'`: lee la señal y agrega o retira la clase CSS destacado. class es la lista de clases de estilo; el punto indica una clase particular; dos puntos separan clave y expresión.
- `'[attr.aria-pressed]': "appFavorito() ? 'true' : 'false'"`: establece un atributo de accesibilidad para un botón alternable. El operador condicional `condición ? valorSiVerdadero : valorSiFalso` selecciona un texto. Queremos true/false como textos del atributo, no borrar el atributo cuando el valor sea falso. ARIA es un conjunto de atributos que expresan información a tecnologías de asistencia.
- `[class...]` refleja aspecto, `[attr...]` refleja semántica. Ninguno cambia la señal por sí mismo. En `this.favorito.set(!this.favorito())`, el signo `!` invierte el booleano.
- Usa un botón HTML nativo con nombre visible constante, `type="button"` y evento click. Al recibir foco, Enter o Espacio producen activación nativa del botón; no añadas un manejador de teclado que duplique la acción ni sustituir por un div con clic. No retires el indicador de foco. Un estado comunicado por ARIA no arregla por sí solo un control no alcanzable.
- CSS `.destacado { outline: 3px solid #176754; }` selecciona elementos con esa clase; outline dibuja contorno, px mide píxeles, solid es línea continua, y el # introduce un color hexadecimal. Para no depender de color o contorno, añade un texto separado que indique estado y una regla de foco visible distinta. La propiedad outline-offset separa el contorno del borde; el signo `:focus-visible` selecciona el foco cuando debe destacarse visualmente.

![Estado, host y acceso por teclado](../assets/mapa-06.svg)

## Construye un botón alternable

En src/main.ts conserva el montaje app-root. Define primero la directiva con entrada y enlaces de host, después el componente que la importa y controla su estado. Predice señal, clase, atributo y texto antes del clic, después del primer y segundo clic, y lo que debería pasar al activar el botón con teclado.

```typescript
import { Component, Directive, input, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Directive({
  selector: '[appFavorito]',
  standalone: true,
  host: {
    '[class.destacado]': 'appFavorito()',
    '[attr.aria-pressed]': "appFavorito() ? 'true' : 'false'"
  }
})
export class Favorito {
  appFavorito = input(false);
}

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [Favorito],
  template: `<h1>Agenda</h1>
<button type="button" [appFavorito]="favorito()" (click)="alternar()">Favorito</button>
<p>Estado: {{ favorito() ? 'Marcado' : 'Sin marcar' }}</p>`,
  styles: [`.destacado { outline: 3px solid #176754; }
button:focus-visible { outline: 3px dashed #1E3A5F; outline-offset: 3px; }`]
})
export class Agenda {
  favorito = signal(false);
  alternar() { this.favorito.set(!this.favorito()); }
}
bootstrapApplication(Agenda);
```

<details>
<summary>Después de predecir: compara</summary>

Empieza false, sin clase destacado, aria-pressed="false", Estado: Sin marcar. Un clic cambia a true, aparece la clase y el atributo vale "true", Estado: Marcado. Otro clic restaura false. El botón se llama Favorito en ambos estados (un nombre estable para la función alternable). En navegador, Tab debería permitir alcanzar el botón y Enter o Espacio alternar una sola vez; comprueba visualmente el foco y en el inspector el atributo; no digas que el lector de pantalla fue probado si no lo usaste. Cambia el valor inicial a true y repite las dos activaciones: el primer cambio va ahora a false.

</details>

### Diagnóstico

Si el contorno se mantiene aunque el texto cambie, revisa que el enlace de clase lea la entrada y que CSS seleccione la clase de la directiva. Si el texto y contorno cambian pero aria-pressed permanece true, inspecciona el atributo sin basarte en el color. Prueba ambos valores. Si Tab no llega al control, revisa su etiqueta; un div con evento click no ofrece por defecto la misma interacción que un botón. Usa el elemento nativo y evita eliminar el foco de teclado. Una directiva no garantiza accesibilidad completa: evalúa nombre, foco, teclado y estado con el navegador real.

## Prácticas independientes

- **Fácil · Ruta guardada:** inicia señal guardada en true, usa directiva appFavorito y nombre de botón «Guardar ruta». Entrega plantilla, clase del componente y traza señal/clase/aria/texto para antes y después de dos clics (texto «Guardada» o «No guardada»). Criterio: los cuatro indicadores concuerdan, el nombre del botón no cambia.
- **Intermedia · Dos temas:** crea dos botones «Tema claro» y «Tema oscuro» con respectivas señales inicialmente true y false. Reutiliza Favorito en ambos, y un método por botón que invierta únicamente su señal; muestra dos textos de estado. Entrega clase y plantilla, tabla inicial, clic oscuro, clic claro, clic oscuro. Aceptación: al cambiar un botón no cambia el estado del otro, ni su atributo, clase o texto. Son dos marcas independientes, no una elección exclusiva.
- **Difícil · Diagnóstico de acceso:** un componente tiene `marcado = signal(false)`, `alternar() { this.marcado.set(!this.marcado()); }` y usa `<div [appFavorito]="marcado()" (click)="alternar()">Recordatorio</div>`. La directiva usa `'[class.destacado]': 'appFavorito()'` y `'[attr.aria-pressed]': "'true'"` como valor fijo; conserva el resto del código guiado y añade un párrafo de estado. Entrega cambios mínimos para el host y semántica, tabla en false y true, más pasos de comprobación en navegador: Tab, activación Enter, activación Espacio, inspección atributo y texto. Si solo puedes leer, describe el procedimiento y resultado previsto como pendiente. Criterio: reparar ambas causas, no basta con que el clic de ratón funcione ni con que el contorno cambie.

[Pistas graduales](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.

- **24 h:** señal true y enlace de host class.destacado y attr.aria-pressed. Predice ambos valores.
- **7 días:** señal inicialmente false; tras dos clics, un tercer clic. Anota clase, atributo y nombre visible del botón «Marcar».
- **30 días:** aula con botón nativo que alterna señal pero host usa clase fija true y aria-pressed correcto. Diseña prueba de ambos estados, repara enlace de clase, verifica diferencia entre estilo y semántica.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-06). Evaluación del módulo 2 en el cierre de [08](08-servicios-e-inyeccion.md); no se exige antes.

**Fuentes primarias:** [directivas de atributo](https://angular.dev/guide/directives/attribute-directives), [elementos host](https://angular.dev/guide/components/host-elements), [accesibilidad](https://angular.dev/best-practices/a11y), consultadas 30/12/2026. **Evidencia:** lectura y contraste del modelo; ejecución Angular, DOM, navegación por teclado, lector de pantalla y observación con estudiantes pendientes.

[Continúa con el capítulo 07](07-pipes-filtros-y-ordenamiento.md).
