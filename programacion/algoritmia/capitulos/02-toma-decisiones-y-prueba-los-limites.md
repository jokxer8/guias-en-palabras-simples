# 02 · Toma una decisión y comprueba el límite

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-datos-pasos-y-resultado.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras entrada, pasos y salida.

`≥` incluye igualdad; `>` no. La asignación `←` guarda un valor; `si no` solo se toma cuando falla la condición.

No se necesita programa: la sangría agrupa lo que sucede en cada camino; `+` suma los importes a mostrar.

**Predice antes de comprobar:** Compara 499, 500 y 501; cambia el límite a 700 y predice el efecto.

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

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Una entrada al museo cuesta 20 si edad < 12 y 50 si no; traza 11,12,13. **Aceptación:** Traza la condición para las tres edades y explica cómo se elige una sola rama por valor.

### Intermedia · transfiere

Una entrega cuesta 40, gratis desde 300; diseña la regla y prueba 299,300,301. **Aceptación:** Escribe los dos caminos de la regla de envío y prueba un importe inferior, uno igual y uno superior al umbral.

### Difícil · decide

Una tarjeta permite préstamo con saldo ≥ 100; detecta error en saldo > 100 sin mirar solución. **Aceptación:** Identifica qué caso permite detectar el error del operador, corrige la condición y verifica las tres entradas de borde.

**Diagnóstico:** Si el borde toma la rama incorrecta, comprueba el operador antes de cambiar números.

[Pistas graduales](../practicas/02-pistas-3-0.md) · [Rectifica tu solución](../practicas/02-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: explica qué decisión tomaste; registra ninguna ayuda, una pista, varias o solución consultada.
- 24 horas: repite el reto fácil con un dato o nombre distinto.
- 7 días: combina el caso intermedio con entrada, pasos y salida.
- 30 días: resuelve otro caso difícil con datos ficticios y explica los límites del método.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.

[Referencia conceptual: control de flujo y decisiones](https://docs.python.org/3/tutorial/controlflow.html#if-statements) (ejemplo en Python como referencia del concepto; no necesitas ese lenguaje para este capítulo).
