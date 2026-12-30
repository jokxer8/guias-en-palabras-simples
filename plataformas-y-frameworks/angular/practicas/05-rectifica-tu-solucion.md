# 05 · Rectifica tu solución

[Capítulo](../capitulos/05-comunica-componentes-con-entradas-y-salidas.md) · [Pistas](05-pistas.md)

Consulta tras el intento. Los fragmentos indican qué sustituir en el archivo completo del capítulo; conserva imports, arranque y selector raíz.

## Fácil · Materiales

En Tarjeta, utiliza estas propiedades y método, y cambia la plantilla hija:

```typescript
material = input.required<string>();
pedido = output<string>();
elegir() { this.pedido.emit(this.material()); }
```
```html
<button type="button" (click)="elegir()">{{ material() }}</button>
```

En Mostrador conserva imports: [Tarjeta], cambia señal y método:

```typescript
seleccion = signal('Sin pedido');
guardar(valor: string) { this.seleccion.set(valor); }
```
```html
<app-tarjeta [material]="'Cuerda'" (pedido)="guardar($event)"></app-tarjeta>
<app-tarjeta [material]="'Papel'" (pedido)="guardar($event)"></app-tarjeta>
<p>{{ seleccion() }}</p>
```

| Acción | Emisión | Último pedido |
|---|---|---|
| Inicial | ninguna | Sin pedido |
| Papel | Papel | Papel |
| Cuerda | Cuerda | Cuerda |

Si la hija emite Cuerda fija, el segundo paso falla. Recupera la lectura material() y repite. Otros nombres de clase, señal o salida son válidos si el contrato coincide. Reintenta con «Arena» y «Tiza», pulsa primero Tiza.

## Intermedia · Horarios

En Tarjeta usa entrada, salida y método numéricos:

```typescript
hora = input.required<number>();
avisado = output<number>();
elegir() { this.avisado.emit(this.hora()); }
```
```html
<button type="button" (click)="elegir()">{{ hora() }}</button>
```
En Mostrador:

```typescript
seleccion = signal(0);
segunda = signal(11);
guardar(valor: number) { this.seleccion.set(valor); }
cambiar() { this.segunda.set(14); }
```
```html
<app-tarjeta [hora]="8" (avisado)="guardar($event)"></app-tarjeta>
<app-tarjeta [hora]="segunda()" (avisado)="guardar($event)"></app-tarjeta>
<button type="button" (click)="cambiar()">Cambiar segunda</button>
<p>{{ seleccion() }}</p>
```

| Acción | Horas visibles | Selección |
|---|---|---|
| Inicial | 8,11 | 0 |
| Clic 11 | 8,11 | 11 |
| Cambiar segunda | 8,14 | 11 |
| Clic 14 | 8,14 | 14 |
| Clic 8 | 8,14 | 8 |

Si cambiar() también cambia seleccion, el tercer estado falla. Si elegir() emite una hora fija, falla al pulsar 14. Separa las dos señales y comprueba la salida actual. Es válido reutilizar un mismo método de guardado con datos numéricos; no convertirlos a texto. Reintenta con 6 y 13, cambia la segunda a 16.

## Difícil · Dos fallos

El primer cambio es `this.enviado.emit(this.etiqueta())`. El segundo receptor debe ser `(enviado)="guardar($event)"`.

| Código | Clic Azul: salida | Padre | Clic Rojo: padre |
|---|---|---|---|
| Defectuoso | Rojo | Rojo | Rojo |
| Solo cambia elegir | Azul | Rojo | Rojo |
| Ambas reparaciones | Azul | Azul | Rojo |

La etiqueta Azul no prueba que el dato transmitido sea Azul. El primer fallo altera el dato antes de emitirlo; el segundo descarta un dato correcto. Repara ambos y repite los dos clics. Se aceptan nombres distintos si preservan dirección del flujo y fuente única de selección. Reintenta con Verde y Plata, pon el valor fijo Verde y comprueba el clic Plata.
