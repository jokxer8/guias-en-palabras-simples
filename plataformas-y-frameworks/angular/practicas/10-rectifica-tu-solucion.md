# 10 · Rectifica tu solución

[Capítulo](../capitulos/10-rutas-navegacion-y-paginas-hijas.md) · [Pistas](10-pistas.md)

## Fácil · Agenda

Conserva el path raíz y comodín. En rutas cambia solo el objeto padre y sus hijos; puedes mantener nombres de clases si editas su contenido:

```typescript
{ path: 'agenda', component: Exposicion, children: [
  { path: '', redirectTo: 'hoy', pathMatch: 'full' },
  { path: 'hoy', component: Mapa },
  { path: 'semana', component: Horario }
] }
```

Cambia título Exposición por Agenda y textos de Mapa/Horario por Hoy/Semana. En raíz vincula /agenda y en padre /agenda/hoy y /agenda/semana. / muestra Entrada; /agenda termina en /agenda/hoy con Agenda y Hoy; /agenda/semana muestra Agenda y Semana; /otra muestra Página no encontrada. Cambiar solo los enlaces deja rutas inexistentes. Corrige tabla y enlaces juntos y repite pulsando Hoy desde Semana. Otros nombres de clase son válidos si apuntan a vistas correctas.

## Intermedia · Taller

Usa padre taller con título Taller y asigna vistas de Materiales y Tareas, con sus clases previamente declaradas. Hijos en este orden:

```typescript
{ path: '', redirectTo: 'tareas', pathMatch: 'full' },
{ path: 'materiales', component: Materiales },
{ path: 'tareas', component: Tareas }
```

Mantén RouterOutlet en padre, enlaces /taller/materiales y /taller/tareas. La raíz ofrece /taller. /taller redirige a /taller/tareas, /taller/materiales muestra Taller y Materiales, /taller/tareas muestra Taller y Tareas. Navegar de Materiales a Tareas y volver atrás retorna Materiales. Si falta full, una redirección vacía por prefijo puede capturar materiales/tareas; restáuralo. Comprueba también /taller directamente y después pulsa Materiales cuando estás en Tareas. No cambies la ruta comodín.

## Difícil · Exposición sin mapa

Con solo el defecto de orden (comodín primero) / y /sala/horario quedan capturados por NoEncontrada. /desconocida también muestra esa página, por eso probar únicamente una dirección inválida no descubre nada. Mueve `{ path: '**', component: NoEncontrada }` al final. Con solo el defecto del padre sin salida, / y /desconocida muestran las vistas previstas; /sala/horario activa la ruta hija, pero no se dibuja en Exposicion. Restaura `<router-outlet></router-outlet>` dentro de la plantilla del padre con RouterOutlet en imports. Después de ambos arreglos: / Entrada; /sala/horario Exposición, Horario; /desconocida Página no encontrada. Repite /sala (redirige a /sala/mapa) y /sala/mapa. Sin entorno real, limita la conclusión a tabla prevista.
