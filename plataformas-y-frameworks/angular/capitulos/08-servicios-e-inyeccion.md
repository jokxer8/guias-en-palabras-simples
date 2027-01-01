# 08 · Servicios e inyección de dependencias

[← Capítulo 07](07-pipes-filtros-y-ordenamiento.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 09](09-ciclo-de-vida-limpieza-y-resize.md)

Dos mostradores administran el mismo turno. Si cada pantalla guarda su propia cantidad de fichas, una puede entregarlas mientras la otra sigue mostrando el valor anterior.

**Capacidad:** separar la responsabilidad compartida mediante un servicio y comprobar límites y transiciones. **Requisitos:** [señales y eventos](03-estado-datos-y-eventos.md), [composición](05-comunica-componentes-con-entradas-y-salidas.md), [directivas](06-directivas-host-y-accesibilidad.md), [vista derivada](07-pipes-filtros-y-ordenamiento.md). [Laboratorio opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

Un servicio es una clase que organiza una responsabilidad sin dibujar una plantilla. Dependencia es lo que otra clase necesita para funcionar. Inyectar significa pedir a Angular la instancia en vez de construirla por nuestra cuenta.

- @Injectable({ providedIn: 'root' }) indica que Angular puede suministrar el servicio desde el inyector raíz de esta aplicación. Sin proveedores adicionales, los dos componentes usan la misma instancia. providers: [Fichas] dentro de un componente crea un proveedor local y puede separar su estado.
- `servicio = inject(Fichas)` pide la instancia identificada por Fichas. Se llama en el inicializador de la propiedad de un componente construido por Angular, no dentro de un clic.
- `private fichas = signal(3)`: private evita acceso directo desde consumidores TypeScript; `restantes = this.fichas.asReadonly()` permite leer la señal pero no hacer set desde el componente. Esto organiza responsabilidades, no constituye una frontera de seguridad.
- `if (this.fichas() > 0) { ... }` ejecuta el bloque entre llaves si queda una ficha. El botón disabled mejora la interacción pero no reemplaza esta regla: el método puede llamarse por otra vía.
- imports: [Mostrador] permite usar la etiqueta del hijo. Dos etiquetas app-mostrador representan dos componentes, no dos servicios raíz. servicio.restantes() lee la señal a través del objeto compartido.

![Dos vistas, una responsabilidad compartida](../assets/mapa-08.svg)

## Comparte las fichas

Construye el servicio y luego el componente que lo consume. Conserva el anfitrión app-root. Predice cuánto muestran ambos al inicio, tras clics alternados y al cuarto intento.

```typescript
import { Component, Injectable, inject, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';
@Injectable({ providedIn: 'root' })
export class Fichas {
  private fichas = signal(3);
  restantes = this.fichas.asReadonly();
  usar() {
    if (this.fichas() > 0) {
      this.fichas.set(this.fichas() - 1);
    }
  }
}
@Component({
  selector: 'app-mostrador', standalone: true,
  template: `<p>Restantes: {{ servicio.restantes() }}</p>
<button type="button" (click)="servicio.usar()" [disabled]="servicio.restantes() === 0">Usar ficha</button>`
})
export class Mostrador {
  servicio = inject(Fichas);
}
@Component({
  selector: 'app-root', standalone: true, imports: [Mostrador],
  template: `<h1>Turnos</h1>
<section><h2>Recepción</h2><app-mostrador></app-mostrador></section>
<section><h2>Consulta</h2><app-mostrador></app-mostrador></section>`
})
export class Turnos {}
bootstrapApplication(Turnos);
```

<details>
<summary>Después de predecir: compara</summary>

Ambos 3 al inicio, luego 2/2, 1/1, 0/0, 0/0. Ambos botones quedan inactivos. La guarda también protege de una llamada directa al método. Cambia inicio a 1 y observa que el primer clic afecta ambas vistas. Recargar reconstruye el estado en memoria; no hay persistencia.

</details>

### Diagnóstico

Si uno baja y otro no, busca una instancia creada por separado o un proveedor local. Si baja de cero mediante una llamada directa, el control visual no basta: recupera la condición en el servicio. Si Angular indica error de inyección, comprueba clase importada, proveedor y contexto de inject. No lo muevas al clic. Este ejemplo no usa datos reales ni demuestra autenticación, persistencia o concurrencia.

## Prácticas independientes

- **Fácil · Cupones:** servicio Cupones empieza en 2 y usa uno si queda alguno. Dos vistas lo consumen. Entrega servicio y componente adaptados, traza inicial y tres intentos alternados. Aceptación: ambos reflejan el mismo saldo, nunca negativo.
- **Intermedia · Pases:** servicio empieza 5, gasto de dos solo si quedan al menos dos, botón deshabilitado si restantes < 2 (menor que dos). Entrega método y plantilla, traza de tres intentos y prueba desde 2. Aceptación: saldo impar se conserva, incluye límite igual, ambas vistas actualizadas.
- **Difícil · Espacios:** servicio inicia 1 y tiene `usar() { this.fichas.set(this.fichas()-1); }`. Dos mostradores declaran providers: [Fichas] en @Component; resto igual al ejemplo. Repara ambos defectos. Entrega cambios y traza inicial, clic primero, intento segundo, dos llamadas directas al servicio. Aceptación: sin proveedor local, guarda central, prueba discriminante de cada defecto.

[Pistas graduales](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.
- **24 h:** servicio inicia 4, dos vistas alternan tres intentos; traza ambas.
- **7 días:** servicio inicia 3, gasto de dos con guarda >=2. Dos intentos. Anota saldo y botón.
- **30 días:** una vista gastó una de 3 fichas, otra conserva 3 porque declara proveedor local. Identifica causa y diseña comprobación conjunta hasta cero.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-08).

## Cierre del módulo 2

Resuelve la [evaluación específica](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) de composición, semántica de host, vista derivada y responsabilidad compartida. Consulta capítulos 05–08; registra predicción y ayudas usadas. [Rúbrica sobre 100](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos), distinta de autonomía. [Rectificación específica](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-2) tras intentar. Refuerza [composición](05-comunica-componentes-con-entradas-y-salidas.md) y [orden](07-pipes-filtros-y-ordenamiento.md) antes de continuar [09](09-ciclo-de-vida-limpieza-y-resize.md).

**Fuentes primarias:** [inyección](https://angular.dev/guide/di), [servicios](https://angular.dev/guide/di/creating-and-using-services), consultadas 31/12/2026. **Verificación:** [evidencia documental y contraste de modelos](../verificacion/README.md), no ejecución Angular, DI, DOM ni observación educativa.

[Anterior: 07](07-pipes-filtros-y-ordenamiento.md) · [Siguiente: 09](09-ciclo-de-vida-limpieza-y-resize.md)
