# 12 · Formularios dirigidos por plantilla

[← Capítulo 11](11-guards-resolvers-y-carga-diferida.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Consulta el Plan Maestro

Un taller recibe una cantidad de materiales entre 1 y 5 unidades enteras. Un dato inválido no debe sustituir el último envío correcto.

**Capacidad observable:** Validar un campo y conservar el resultado previo cuando el formulario es inválido. **Requisitos:** lectura de [capítulo anterior](11-guards-resolvers-y-carga-diferida.md); [preparación opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

- Un formulario agrupa campos y una acción de envío. `FormsModule` habilita las directivas de formularios basados en plantilla. `#pedido="ngForm"` declara una referencia de plantilla (el signo # crea el nombre local) al objeto NgForm. `name` identifica el control; `[(ngModel)]="cantidad"` enlaza en ambos sentidos la entrada con una propiedad; los corchetes y paréntesis juntos combinan recibir el dato y comunicar su cambio.
- `type="number"` ofrece una entrada numérica; `required` exige presencia, `min="1"` y `max="5"` establecen límites inclusivos. Usamos cantidades enteras en esta ficha; si permites decimales, debes decidir y validar esa regla aparte. `#unidades="ngModel"` permite consultar su estado. `touched` significa que perdió el foco; `invalid` señala error. `&&` requiere ambas condiciones; `!` invierte un booleano.
- `(ngSubmit)` invoca el método al enviar; `[disabled]` enlaza el estado del botón, no sustituye la validación dentro del método. `number | null` admite un número o ausencia; `=== null` comprueba ausencia exacta. `||` significa o; `<` y `>` comprueban límites. `Number.isInteger` acepta únicamente números enteros; `return` termina la función sin modificar el último valor.
- Escribe en el componente de práctica de 01; importa Component, FormsModule y bootstrapApplication. El texto dentro de label enlaza con el campo por id; role="alert" anuncia aviso. No hay backend ni envío por red.

![Entrada y estado: Válida: guarda; Inválida: conserva](../assets/mapa-12.svg)

## Ejemplo progresivo

```typescript
import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { bootstrapApplication } from '@angular/platform-browser';
@Component({
  selector: 'app-root', standalone: true, imports: [FormsModule],
  template: `<form #pedido="ngForm" (ngSubmit)="guardar()">
    <label for="cantidad">Unidades enteras (1 a 5)</label>
    <input id="cantidad" name="cantidad" type="number" required min="1" max="5"
      [(ngModel)]="cantidad" #unidades="ngModel">
    @if (unidades.touched && (unidades.invalid || !entera())) {
      <p role="alert">Revisa la cantidad</p>
    }
    <button type="submit" [disabled]="pedido.invalid || !entera()">Guardar</button>
  </form><p>Último envío: {{ ultimo }}</p>`
})
export class Raiz {
  cantidad: number | null = null;
  ultimo = 'Sin envío';
  entera() { return Number.isInteger(this.cantidad); }
  guardar() {
    if (this.cantidad === null || !this.entera() ||
        this.cantidad < 1 || this.cantidad > 5) { return; }
    this.ultimo = 'Guardado: ' + this.cantidad;
  }
}
bootstrapApplication(Raiz);
```
Predice la secuencia de envíos: vacío, 3, 0, 1, 5, 6, 2.5. Indica estado de botón, aviso después de perder foco y último envío antes de probar.

<details>
<summary>Después de predecir: compara</summary>

Vacío, 0, 6 y 2.5 se rechazan. 3, 1 y 5 se aceptan; último envío avanza a Guardado: 3, Guardado: 1 y Guardado: 5 respectivamente; el valor inválido no lo reemplaza. Cambiar max=5 por 4 en plantilla provoca desacuerdo con el método.

</details>

## Diagnóstico

Si el control no se registra, comprueba FormsModule y name. Si el aviso aparece antes de interactuar, revisa touched. Si una llamada directa a guardar modifica con 6, la regla del método no reproduce los límites. Una validación del navegador nunca sustituye una del servidor.

## Prácticas independientes

### Fácil · Paquetes

Acepta unidades enteras 2–6. Entrega controles y tabla vacío,1,2,4,6,7,3.5; distingue aviso tras perder foco.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Intermedia · Turnos

Último envío comienza Sin envío. Regla entero 1–4. Simula envíos 2,5,4, vacío. Entrega traza y método que no sobrescribe con inválido.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Difícil · Taller

La plantilla exige 1–5 pero el método solo comprueba >0 y <=5. Entrega reparación para 2.5, vacío, 1,5,6; señala por qué disabled no basta.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

[Pistas graduales](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.

- **24 h:** predice 0,1,5,6 en la regla original.
- **7 días:** en pedido 2–3, registra último tras 3,1,2.
- **30 días:** botón se habilita con entero 1–4 pero regla de método admite 5; repara y contrasta 4,5 y 3.5.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-12).

**Fuentes primarias:** [template-driven-forms](https://angular.dev/guide/forms/template-driven-forms), [form-validation](https://angular.dev/guide/forms/form-validation). Consultadas 02/01/2027. **Verificación:** [contraste de modelos y límites](../verificacion/README.md); no acredita ejecución del framework ni aprendizaje.

[Anterior: 11](11-guards-resolvers-y-carga-diferida.md) · [Siguiente: plan del capítulo 13](../PLAN-MAESTRO.md)
