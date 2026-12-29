# 02 · Componentes, plantillas y estilos

[← Capítulo 01](01-que-es-angular-y-primera-app.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 03](03-estado-datos-y-eventos.md)

Una feria coloca el nombre de cada puesto en letras grandes y el horario debajo. Cuando cambia el color del título no debería cambiar el nombre del puesto. Hoy separamos las piezas de una tarjeta de información antes de añadir datos cambiantes o botones.

**Capacidad:** construir una tarjeta estática con título, párrafo y estilos específicos, distinguir selector, plantilla, clase y título de pestaña. **Requisitos:** [capítulo 01](01-que-es-angular-y-primera-app.md) y [preparación](../PREPARA-TU-ENTORNO.md). Puedes resolver en papel; la ejecución requiere entorno compatible.

**Recupera sin mirar:** qué pieza conecta la zona HTML al componente? Qué lenguaje describe el párrafo? Qué archivo daba título a la pestaña? Comprueba tus respuestas con el capítulo anterior.

## Las piezas que vas a usar

Una plantilla HTML es la estructura de una pieza. `<h1>Feria</h1>` representa un título principal, no solo letra grande. `<p>Horario</p>` representa un párrafo. CSS cambia apariencia: `h1 { color: navy; }` selecciona títulos h1 y asigna el color azul marino (las llaves agrupan declaraciones; dos puntos separan propiedad y valor; el punto y coma termina una declaración). `color` cambia el color del texto y `background-color` el del fondo; un valor `white` significa blanco. `font-size: 24px;` usa píxeles CSS (unidad de medida visual, no píxeles físicos necesariamente).

El decorador `@Component` recibe una configuración. En el capítulo anterior ya usamos `selector`, `standalone` y `template`; ahora añadimos `styles`, que es el CSS del componente. Se permite una cadena de texto. Para escribir varias líneas usamos comillas invertidas (backticks), en lugar de comillas simples. La coma separa `template` de `styles`. En un componente con el encapsulamiento predeterminado, los estilos de la pieza se aplican a sus elementos internos; no constituyen una barrera de seguridad ni se promete ausencia de todos los estilos globales.

La clase sigue vacía: no necesita datos variables para mostrar texto fijo. Un título de pestaña sigue en el HTML anfitrión; no se modifica al cambiar un h1. Una tarjeta estática podría hacerse sin Angular; usamos el componente para aprender una estructura que ampliará su comportamiento más adelante.

![Una clase y configuración definen una pieza de pantalla](../assets/mapa-02.svg)

## Construye un cartel por etapas

Conserva el anfitrión del capítulo 01 (selector `app-root` en HTML y título de pestaña «Biblioteca de prueba»). Empieza con una plantilla de solo un h1, predice el título visible y el de la pestaña. Añade luego el párrafo; por último el estilo. No cambies todo a la vez, así sabrás qué provocó cada diferencia.

Predice antes de abrir el resultado: cuál de los dos textos recibirá color azul marino? Qué ocurrirá si cambias solo el valor de esa regla a `black`?

**Archivo `src/main.ts` completo:**

```typescript
import { Component } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `<h1>Puesto de mapas</h1>
<p>Horario: 9 a 12</p>`,
  styles: `h1 { color: navy; background-color: white; font-size: 24px; }
p { color: black; background-color: white; }`
})
export class Cartel {}

bootstrapApplication(Cartel);
```

<details>
<summary>Después de predecir: revisa los cambios</summary>

Se espera un encabezado «Puesto de mapas» azul marino sobre fondo blanco, y un párrafo negro «Horario: 9 a 12» sobre blanco. El título de la pestaña continúa igual. Si cambias únicamente `navy` a `black`, el texto del encabezado se vuelve negro; su tamaño, contenido y el horario se conservan. Restaura el valor. Compara también el resultado de cambiar únicamente el texto del encabezado: la regla selecciona h1, no busca palabras específicas. Son resultados esperados según las reglas, no una ejecución real ya realizada.

</details>

### Diagnóstico

Si el encabezado aparece pero no con el color esperado, revisa la regla: `p { color: navy; }` selecciona el párrafo, no el título. Lee la vista y el selector mediante el inspector de elementos del navegador si dispones de él. Restaura la regla h1 y comprueba ambos elementos, no solo que exista texto azul en la pantalla. Si TypeScript acusa una cadena sin terminar, comprueba las dos comillas invertidas de cada cadena multilínea. No confundas que se vea una pantalla con que se haya compilado tu última versión.

## Prácticas independientes

- **Fácil · Afiche:** conserva el anfitrión anterior; crea una tarjeta «Sala de lectura» y párrafo «Aforo: 12» con h1 negro de 24px y p azul marino, ambos sobre blanco. Entrega los fragmentos template/styles y una predicción de los dos elementos y pestaña. Criterio: h1 y p semánticos, color distinto por elemento y texto exacto. No cambies la pestaña.
- **Intermedia · Ruta de museo:** el título de pestaña debe ser «Museo de prueba», encabezado «Sala Norte», párrafo «Entrada libre»; h1 azul marino de 30px sobre blanco, p negro sobre blanco. Después cambia únicamente el encabezado a «Sala Sur». Construye los dos archivos de laboratorio completos, predice ambos estados y comprueba que el encabezado conserva tamaño/color y la pestaña no cambia. Criterio: nombres de anfitrión y selector coinciden, título en head, clase y arranque correspondientes, contenido y estilo no se mezclan. Registra si fue ejecución o razonamiento.
- **Difícil · Cartel en revisión:** un componente ya montado con `<h1>Inscripciones</h1><p>Martes</p>` y `p { color: navy; background-color: white; } h1 { color: black; background-color: white; }` presenta un título negro y párrafo azul. Se pide h1 azul marino de 24px y p negro, fondos blancos; textos intactos. Propón una corrección solo en styles, prueba dos contenidos (Inscripciones/Martes; Inscripciones/Jueves). Entrega regla inicial, regla reparada, comprobación de ambos elementos y razón por la que cambiar la plantilla para simular el color no sería una reparación. Si solo consigues que aparezca algo azul, el caso no cumple.

[Pistas graduales](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda, resultado y si hubo ejecución. Un intento conceptual cuenta como razonamiento, no como compilación.

- **24 h:** h1 «Mercado», p «8 puestos», regla `p { color: navy; }`. Indica a cuál se aplica; modifica la regla para afectar solo al h1.
- **7 días:** un cartel usa plantilla «Taller» en h1 y «Cupo 4» en p. Pestaña «Agenda». Cambia cupo a 7 y título de pestaña a «Agenda semanal» sin cambiar el h1. Identifica exactamente los archivos y predice.
- **30 días:** anfitrión `<punto-info></punto-info>`, selector `app-root`, plantilla `<h1>Información</h1><p>10 horas</p>`, estilo `p {color: navy;}`. No aparece nada; al montar correctamente debe verse solo el h1 azul. Propón dos cambios independientes (uno en selector, otro en styles), conserva plantilla y anfitrión, justifica el orden de diagnóstico y comprueba cada estado.

[Rectifica tus repasos después del intento](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-02). El cierre tiene lugar al completar 04; no intentes todavía la evaluación acumulativa.

**Fuentes primarias:** [componentes de Angular](https://angular.dev/essentials/components), [estilos de componentes](https://angular.dev/guide/components/styling), [plantillas](https://angular.dev/guide/templates), consultadas 28/12/2026. **Comprobación:** revisión documental; compilación/ejecución de Angular 22 pendientes; no observación de aprendizaje real.

[Continúa al capítulo 03 →](03-estado-datos-y-eventos.md)
