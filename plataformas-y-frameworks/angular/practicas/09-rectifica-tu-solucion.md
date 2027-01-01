# 09 · Rectifica tu solución

[Capítulo](../capitulos/09-ciclo-de-vida-limpieza-y-resize.md) · [Pistas](09-pistas.md)

## Fácil · Mesa de lectura

Renombra Medidor a Mesa, ajusta import de la raíz a [Mesa], selector y etiqueta a app-mesa, cambia texto a Espacio. No cambies actualizar ni los dos métodos de ciclo. A 700 aparece Medición 700; a 620, Medición 620; cierre Panel retirado; a 900 nada. Si el último evento aún produce Medición, corrige removeEventListener y conserva su misma referencia; verifica también al reabrir (900) y después de otro evento a 850. Un nombre de selector distinto vale si concuerda con la etiqueta.

## Intermedia · Aviso de sala

Cambia ancho por estrecha = signal(false), y el cuerpo de la flecha por:

```typescript
this.estrecha.set(window.innerWidth < 600);
console.log('Estrecha', this.estrecha());
```

Plantilla: `@if (estrecha()) { <p>Estrecha</p> } @else { <p>Amplia</p> }`. Al abrir 600 amplia; 599 estrecha; 601 amplia; al cerrar se retira; evento 500 sin registro y reabrir 500 estrecha. Si usas <=600 (menor o igual), fallará solo en la igualdad entre esos tres valores. Repara a <600; vuelve a probar 600, 601 y 599 y, tras cierre, comprueba ausencia de registros a 300.

## Difícil · Panel fantasma

La función nueva `() => this.actualizar()` no es la registrada. Sustituye exclusivamente por `window.removeEventListener('resize', this.actualizar);` y conserva el resto. Defecto: abrir 750 registra, cerrar imprime retirada, evento 500 imprime Medición pese al cierre. Reabrir imprime 500 y evento 700 produce dos mediciones (una por instancia). Reparado: tras cierre no hay medición 500 hasta abrir, y 700 se imprime una vez. Alternativamente se puede almacenar una sola función en una propiedad y usar esa referencia para registrar y retirar; no crearla cada vez. Repite apertura/cierre dos veces y envía otro evento con todo cerrado; no debería haber ninguna medición. Registra lo que realmente pudiste comprobar.
