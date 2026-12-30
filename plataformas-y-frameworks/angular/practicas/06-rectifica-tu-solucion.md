# 06 · Rectifica tu solución

[Capítulo](../capitulos/06-directivas-host-y-accesibilidad.md) · [Pistas](06-pistas.md)

Los fragmentos se integran en el archivo del capítulo. Conserva la directiva Favorito, imports, estilo, selector y arranque; no son archivos completos.

## Fácil · Ruta guardada

```typescript
guardada = signal(true);
alternar() { this.guardada.set(!this.guardada()); }
```
```html
<button type="button" [appFavorito]="guardada()" (click)="alternar()">Guardar ruta</button>
<p>{{ guardada() ? 'Guardada' : 'No guardada' }}</p>
```

| Acción | Señal | Clase destacado | aria-pressed | Texto |
|---|---|---|---|---|
| Inicial | true | sí | true | Guardada |
| Clic | false | no | false | No guardada |
| Clic | true | sí | true | Guardada |

Un método que fija false reproduce solo el primer clic; el segundo discrimina el error. Invierte la señal en lugar de asignar siempre el mismo valor. Repite con estado inicial false y observa los dos pasos. Otra formulación accesible del nombre visible constante es válida si expresa la misma función.

## Intermedia · Dos temas

```typescript
claro = signal(true);
oscuro = signal(false);
alternarClaro() { this.claro.set(!this.claro()); }
alternarOscuro() { this.oscuro.set(!this.oscuro()); }
```
```html
<button type="button" [appFavorito]="claro()" (click)="alternarClaro()">Tema claro</button>
<p>Claro: {{ claro() ? 'Marcado' : 'Sin marcar' }}</p>
<button type="button" [appFavorito]="oscuro()" (click)="alternarOscuro()">Tema oscuro</button>
<p>Oscuro: {{ oscuro() ? 'Marcado' : 'Sin marcar' }}</p>
```

| Acción | Claro: señal/clase/aria/texto | Oscuro: señal/clase/aria/texto |
|---|---|---|
| Inicial | true/sí/true/Marcado | false/no/false/Sin marcar |
| Oscuro | true/sí/true/Marcado | true/sí/true/Marcado |
| Claro | false/no/false/Sin marcar | true/sí/true/Marcado |
| Oscuro | false/no/false/Sin marcar | false/no/false/Sin marcar |

Enlazar oscuro a claro oculta el error si los valores coinciden tras el primer clic; el estado inicial y el tercer paso lo distinguen. Repara el enlace y repite. Los dos botones no son radio buttons ni mutuamente exclusivos. Reintenta desde ambos false y activa solo claro, después oscuro.

## Difícil · Diagnóstico de acceso

El enlace correcto dentro de host es `'[attr.aria-pressed]': "appFavorito() ? 'true' : 'false'"`. El elemento correcto y el texto:

```html
<button type="button" [appFavorito]="marcado()" (click)="alternar()">Recordatorio</button>
<p>{{ marcado() ? 'Marcado' : 'Sin marcar' }}</p>
```

| Señal | Clase | Atributo defectuoso | Atributo correcto |
|---|---|---|---|
| false | ausente | true | false |
| true | presente | true | true |

Con el div, la traza de clic no acredita la activación por teclado. Corrigiendo solo el elemento, aria permanece incorrecto en false. Corrigiendo solo aria, el div sigue sin alcance ni activación nativa por teclado. En navegador, Tab debe llegar al botón y mostrar foco; pulsa Enter: una alternancia a true y texto Marcado. Pulsa Espacio: una alternancia a false y Sin marcar. Inspecciona aria-pressed en ambos estados. Si no se dispone de navegador Angular, registra esperado y pendiente, no aprobado. Reintenta con nombre «Avisar» e inicio true: ambas activaciones deben invertir una vez y conservar nombre.
