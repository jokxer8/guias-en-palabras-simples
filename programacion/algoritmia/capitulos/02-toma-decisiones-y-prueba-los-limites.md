# 02 · Toma una decisión y comprueba el límite

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-datos-pasos-y-resultado.md)

**Al terminar:** Escribir dos caminos y elegir pruebas que detecten si pusiste mal el límite.

![Lee el subtotal → ¿Alcanza RD$500? → Sí: 0 · No: 75](../assets/02-recorrido.svg)

## Antes de empezar

Un pedido de RD$499 paga envío, pero uno de RD$500 ya no. La diferencia no es la cuenta, sino la regla: **desde** RD$500 incluye el propio 500. En papel escribirás una **condición**, una pregunta con respuesta sí o no. El símbolo `≥` significa «mayor o igual que». Para saber si la regla quedó bien, mirarás tres pedidos: uno justo debajo, uno en el límite y uno justo por encima.

`si no` no es otra prueba: es lo que haces cuando la primera no se cumple. `envío ← 75` anota el costo de envío; el total se calcula al final sumando ese costo al subtotal. Para un pedido en el límite, predice qué rama toma la regla y por qué.

## ¿Por qué?
Un pedido viaja gratis desde RD$500. Si escribes la regla sin aclarar qué pasa exactamente con RD$500, el resultado puede cambiar sin que lo notes.

## ¿Para qué?
Escribir dos caminos y elegir pruebas que detecten si pusiste mal el límite.

## ¿Cómo?
El subtotal es el precio antes de sumar el envío. Estas pruebas usan importes enteros para que puedas concentrarte en la regla.

```text
recibir subtotal (pesos enteros no negativos)
si subtotal ≥ 500:
    envío ← 0
si no:
    envío ← 75
mostrar envío y subtotal + envío
```

**Comprueba el resultado.** Con 499 el envío es 75 y el total es 574. Con 500 el envío es 0 y el total es 500. Con 501 el envío sigue en 0.

## ¿Cuándo usarlo?
Cuando una regla cambia al llegar a un valor: precio mínimo, cupo o nota de aprobación.

## Ponlo en práctica
Cambia solo el límite a 700. Antes de ejecutar en papel, anota los resultados para 699, 700 y 701.

<details>
<summary>Comprueba tu respuesta</summary>

Los envíos son 75, 0 y 0. Si 700 paga, revisa si usaste > en vez de ≥. Si 699 pasa gratis, revisa el valor del límite.

</details>

Siguiente capítulo: [Repite pasos con un contador](03-repite-pasos-con-un-contador.md).
