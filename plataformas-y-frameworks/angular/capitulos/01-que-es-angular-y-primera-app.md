# 01 · Qué es Angular y tu primera aplicación

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-componentes-plantillas-y-estilos.md)

Imagina la pantalla de una biblioteca: tiene un encabezado, un aviso de horario y más adelante podría permitir buscar libros. Es posible construir una página con solo HTML. Cuando una interfaz crece, aparecen tareas repetidas: organizar partes, comunicar datos, responder a acciones. Angular ayuda a organizar esas tareas. Hoy no vamos a construir un sistema de biblioteca; solo haremos que aparezca un aviso y entenderemos por qué aparece.

**Capacidad:** distinguir contenido, presentación, comportamiento, herramientas y aplicación; localizar qué cambia el mensaje visible. Sin requisitos técnicos previos. [Prepara tu entorno](../PREPARA-TU-ENTORNO.md) o sigue la lectura sin instalar nada.

**Explora primero:** Si te piden cambiar «Abierto» por «Cerrado», elegir un color o actualizar la pantalla al pulsar un botón, son las tres el mismo tipo de cambio? Escríbelo antes de leer.

## Las piezas que vas a usar

- **HTML** estructura el contenido que ve el navegador: títulos, párrafos y otros elementos. Una etiqueta de apertura empieza con `<` y acaba en `>`; una de cierre incluye `/`. `<p>Texto</p>` marca un párrafo. Las etiquetas no son parte del texto visible.
- **CSS** modifica presentación (color, tamaño, distribución). No sustituye el contenido ni contiene por sí solo las reglas de un negocio. Veremos una regla en el capítulo 02.
- **JavaScript** es un lenguaje de programación que el navegador ejecuta. Por ejemplo, permite decidir qué mostrar al pulsar un botón. **TypeScript** agrega tipos y otras herramientas de desarrollo al lenguaje; se transforma a JavaScript antes de ejecutar la aplicación. No es necesario dominarlo hoy: aprenderemos por partes; [su guía](../../../programacion/typescript/capitulos/01-entorno-y-primer-programa.md) explica la transformación.
- Un **framework** ofrece estructura, reglas y herramientas para construir aplicaciones. Angular es un framework web, no un lenguaje ni el propio navegador. El compilador y el servidor de desarrollo preparan código; el navegador presenta el resultado. Una **aplicación** reúne archivos y reglas para una necesidad, no solo una pantalla.
- **Componente**: una pieza organizada de interfaz. El componente raíz es la primera pieza de Angular que aparecerá en una zona de la página. Su **plantilla** describe lo que se mostrará. El **selector** es el nombre de la zona que Angular encontrará en el HTML anfitrión. Un selector no es el texto de la pantalla.

![El contenido pasa por las herramientas y llega a la pantalla](../assets/mapa-01.svg)

## Un aviso, paso a paso

Primero solo observa esta estructura HTML: `<app-root></app-root>`. Todavía está vacía. El navegador puede reconocer una etiqueta personalizada, pero por sí sola no sabe qué contenido Angular debe poner en ella. En nuestro laboratorio Angular buscará `app-root` y montará allí el componente raíz.

El siguiente bloque preparado usa pocas piezas; de momento no escribas importaciones de memoria. Sigue esta explicación antes de ver el ejemplo.

| Escritura | Qué significa aquí |
|---|---|
| `import { Component } from '@angular/core';` | Hace disponible una pieza existente de Angular. Las llaves seleccionan el nombre, las comillas delimitan el nombre del paquete y el punto y coma finaliza la instrucción. La barra en el paquete separa partes del nombre. |
| `@Component(...)` | El signo `@` indica un decorador, una anotación que da instrucciones sobre la clase. Paréntesis delimitan el dato que recibe; las llaves internas agrupan su configuración. |
| `selector: 'app-root'` | Dos puntos separan la clave y su valor. La coma separa los pares de configuración. El guion forma parte del nombre de la etiqueta. |
| `standalone: true` | Componente independiente en el sentido de que no requiere ser declarado en un NgModule. `true` significa verdadero (sin comillas, no es texto). |
| `template: '<p>Aviso</p>'` | Un texto HTML entre comillas simples describe el contenido visible. |
| `export class Aviso {}` | Clase: agrupación que puede contener datos y comportamiento; `export` permite utilizarla desde otro archivo. Las llaves finales vacías indican que aún no añadimos comportamiento propio. |
| `bootstrapApplication(Aviso);` | Arranca la aplicación y monta el componente indicado. Los paréntesis contienen la clase que debe iniciar; aquí no lleva comillas. |

**Predice:** el título de la pestaña y el anuncio del párrafo son lugares distintos. Qué texto se verá dentro de la página si cambiamos únicamente el texto en `template`? Apunta tu respuesta.

En un proyecto de Angular 22 desechable, el alojamiento HTML debe contener la etiqueta indicada. Si usas el Playground, utiliza su plantilla inicial, conserva su archivo HTML de alojamiento y verifica que contenga una etiqueta cuyo nombre coincide con el selector; si difiere, adapta el selector al anfitrión, sin cambiar las dos cosas a ciegas. Si el editor del Playground solo permite editar su archivo raíz, conserva el nombre y arranque del componente que ofrece y cambia únicamente la plantilla.

Ejemplo completo para un proyecto de laboratorio local con configuración ya creada por Angular CLI:

**Archivo `src/index.html`** (HTML anfitrión; `<!doctype html>` declara HTML moderno; `html` contiene el documento, `head` reúne información y `body` el contenido visible; `lang` y `charset` indican idioma y codificación; `title` da título a la pestaña; cada atributo usa `=` para asociar un valor entre comillas):

```html
<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><title>Biblioteca de prueba</title></head>
<body><app-root></app-root></body>
</html>
```

**Archivo `src/main.ts`** (TypeScript; sustituye únicamente en el proyecto de laboratorio y conserva la configuración que compila los archivos): 

```typescript
import { Component } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-root',
  standalone: true,
  template: '<p>Biblioteca abierta</p>'
})
export class Aviso {}

bootstrapApplication(Aviso);
```

<details>
<summary>Después de predecir: resultado y explicación</summary>

La pestaña muestra «Biblioteca de prueba» y dentro de la página aparece el párrafo «Biblioteca abierta». Angular conecta el selector con el anfitrión y renderiza la plantilla: no presenta los nombres internos de la clase o del paquete. Cambia únicamente «abierta» por «cerrada» (conserva el resto y respeta el texto que quieres mostrar). La pestaña conserva su título; el párrafo muestra el nuevo aviso. Revertir el cambio recupera el aviso inicial. Esta es una predicción documental, no una captura de ejecución.

</details>

### Si algo no funciona

Si no aparece ningún aviso, primero confirma que modificaste la sesión de práctica y que la compilación terminó. Si los nombres son `app-root` en HTML y `app-aviso` en el selector, no coinciden. Busca un error de montaje en la consola, no cambies el navegador ni desactives comprobaciones; restablece ambos nombres coincidentes y vuelve a observar. Si falla una importación, comprueba el entorno Angular y su versión. El nombre de una clase no basta para crear un elemento visible. Si no hay entorno, explica el diagnóstico como hipótesis.

## Prácticas independientes

Predice primero, realiza o traza el caso, y guarda tu ficha con estado de validación, cambio y justificación. No consultes la solución hasta intentar.

- **Fácil · Identificar:** una clínica ficticia pide (a) cambiar «Turnos» por «Recepción», (b) agrandar ese título y (c) mostrar un mensaje al pulsar un botón. Clasifica los tres cambios por HTML, CSS y programación; explica el papel de Angular y del navegador. Entrega una tabla y un caso en que no necesites Angular. Criterio: cada acción tiene propósito distinto; no se acepta llamar a Angular un lenguaje.
- **Intermedia · Aviso:** partiendo de los archivos del ejemplo, prepara un kiosco ficticio cuyo título de pestaña sea «Kiosco de lectura», y texto inicial «Pausa 15 minutos», después «Servicio disponible». Entrega dos versiones del fragmento alterado, la predicción antes de cada modificación y contraste con el título. Criterio: mantener selector y clase, distinguir los dos lugares y recuperar el texto inicial. Si no hay entorno, entrega traza documental.
- **Difícil · Diagnóstico:** recibes un HTML con `<panel-turno></panel-turno>`, un componente con `selector: 'app-root'`, clase `Aviso` y plantilla `'<p>Turno 8</p>'`. El contenido no aparece aunque los archivos ya compilan. Escribe dos hipótesis (contenido vs enlace), decide qué revisar primero, propón un único cambio en el selector **sin cambiar el anfitrión**, verifica con «Turno 8» y «Turno 9» en la plantilla. Entrega el par anfitrión-selector reparado y explica por qué cambiar únicamente el texto de la plantilla no solucionaría la causa. No actúes sobre un proyecto real.

[Pistas graduales](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md).

## Cierra tu sesión

Evalúa autonomía [0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía); distingue si pudiste ejecutar o solo razonar. Registra el intento, la ayuda y una nueva comprobación.

- **24 h:** etiqueta `<p>Puerta 2</p>`, CSS para color e instrucción que cambia el mensaje al pulsar. Clasifica y explica dónde se ve el resultado.
- **7 días:** título de pestaña «Vivero» y plantilla «Quedan 4 plantas». Decide dónde cambiar solo el título a «Vivero de prueba»; dibuja los dos textos tras el cambio.
- **30 días:** anfitrión `<panel-aula></panel-aula>`, selector `panel-patio`, plantilla «Sala 4». El editor permite cambiar solo HTML. Repara el montaje sin cambiar el aviso y predice qué pasaría si en vez de eso cambias el texto.

[Rectifica tus repasos luego del intento](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-01). La evaluación acumulativa comenzará al terminar su módulo (capítulo 04).

**Fuentes primarias:** [Angular](https://angular.dev/overview), [instalación](https://angular.dev/installation), [arranque](https://angular.dev/api/platform-browser/bootstrapApplication) y [componentes](https://angular.dev/essentials/components), consultadas 28/12/2026. **Comprobación:** revisión documental; compilación y ejecución de Angular 22 pendientes; sin evaluación con estudiantes.

[Siguiente: componentes, plantillas y estilos](02-componentes-plantillas-y-estilos.md).
