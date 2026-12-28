# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-componentes-plantillas-y-estilos.md) · [Pistas](02-pistas.md)

Consulta después del intento. Modelos documentales, ejecución Angular pendiente.

## Fácil · Afiche

```typescript
template: `<h1>Sala de lectura</h1><p>Aforo: 12</p>`,
styles: `h1 { color: black; background-color: white; font-size: 24px; }
p { color: navy; background-color: white; }`
```

Son dos pares de la configuración del ejemplo, no un archivo por sí solos. H1 negro 24px, párrafo azul marino y título de pestaña original. Si ambos reciben azul, verifica el selector de CSS y que tus reglas no seleccionen el mismo elemento; conserva HTML, corrige styles y vuelve a observar ambos. Reintenta con «Aula 4» y «Cupo 9» invirtiendo colores.

## Intermedia · Ruta de museo

```html
<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><title>Museo de prueba</title></head>
<body><app-root></app-root></body>
</html>
```

```typescript
import { Component } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `<h1>Sala Norte</h1><p>Entrada libre</p>`,
  styles: `h1 { color: navy; background-color: white; font-size: 30px; }
p { color: black; background-color: white; }`
})
export class Museo {}

bootstrapApplication(Museo);
```

La versión dos cambia exclusivamente Sala Norte por Sala Sur dentro de template, sin alterar title ni styles. Comprueba ambas versiones: pestaña Museo de prueba, encabezado azul marino 30px, párrafo negro Entrada libre. Una clase distinta es válida si coincide con el nombre pasado al arranque; nombres de selector distintos son válidos si coinciden con anfitrión. Si cambiaste la pestaña al ajustar el encabezado, revisa title y conserva los dos lugares. Reintenta cambiando el párrafo únicamente a «Entrada a las 10».

## Difícil · Cartel en revisión

```typescript
styles: `h1 { color: navy; background-color: white; font-size: 24px; }
p { color: black; background-color: white; }`
```

Antes: Inscripciones negro, Martes azul. Reparado: Inscripciones azul marino de 24px, Martes negro; con Jueves se conserva el reparto. El error fue un selector asociado a una regla incorrecta, no el texto. Cambiar la plantilla para introducir color confunde contenido y presentación y no repara la regla. El caso detecta la solución incompleta que hace azul el párrafo o no añade tamaño. Verifica ambos colores y tamaño. Es válido invertir el orden de las dos reglas sin cambiar los selectores. Reintenta con «Eventos» y «Viernes», exigiendo h1 negro 30px y p azul marino; justifica los cambios.

[Registro de autonomía y rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
