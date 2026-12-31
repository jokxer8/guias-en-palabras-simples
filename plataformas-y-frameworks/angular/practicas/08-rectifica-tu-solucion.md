# 08 · Rectifica tu solución

[Capítulo](../capitulos/08-servicios-e-inyeccion.md) · [Pistas](08-pistas.md)

## Fácil · Cupones

Renombra Fichas a Cupones tanto en servicio como inject; cambia signal(3) por signal(2). Guarda > 0 y decremento uno del ejemplo. Ambas vistas 2/2,1/1,0/0,0/0. Con instancias propias, el primer clic produce 1/2. Elimina proveedores locales y comprueba que las dos lecturas cambien juntas. Repite desde 1. Otra denominación es correcta si ambas piden el mismo servicio.

## Intermedia · Pases

```typescript
usar() {
  if (this.fichas() >= 2) {
    this.fichas.set(this.fichas() - 2);
  }
}
```
En el botón usa [disabled]="servicio.restantes() < 2". Desde 5 las dos vistas muestran 5,3,1,1; desde 2 muestran 2,0,0. Una condición >2 impide gastar saldo exacto; >0 permitiría llegar a -1 con saldo 1. Repara >=2 y prueba límites. Repite desde 6 y llama otra vez tras cero. Una condición equivalente es válida si guarda la operación y no solo el botón.

## Difícil · Espacios

Quita providers: [Fichas] del decorador Mostrador; mantén providedIn: 'root' en Fichas, inject en cada componente. Recupera usar() con la guarda >0 del capítulo. Desde 1 el primer clic produce 0/0; segundo y llamadas directas conservan 0/0. Si solo reparas guarda, todavía quedan dos instancias y se puede gastar dos veces el único cupo. Si solo retiras proveedor, llamadas directas restan bajo cero. Comprueba ambas condiciones. Repite desde 2, alterna intentos hasta cero y llama directamente una vez. Si falta entorno, registra traza prevista, no acreditación.
