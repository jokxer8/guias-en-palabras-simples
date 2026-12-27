# 03 · Repite pasos con un contador

[Anterior](02-toma-decisiones-y-prueba-los-limites.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](04-encuentra-el-mayor-valor-de-una-lista.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras condición y límite inclusivo.

`MIENTRAS` pregunta antes de cada vuelta; `<` excluye igualdad; `+ 1` incrementa el contador. Sangría delimita el cuerpo.

**Predice antes de comprobar:** Predice las vueltas para cero y tres; sustituye `<` por `≤` y comprueba qué vuelta sobra.

Una mesa debe entregar la misma credencial a cada participante. Antes de automatizar, comprueba cuántas veces se ejecuta el paso.

## Antes de seguir

En el capítulo anterior probaste una condición una vez. `MIENTRAS` vuelve a preguntarla antes de cada vuelta. Con una credencial pedida, `0 < 1` permite la primera entrega y `1 < 1` detiene el recorrido. Así puedes explicar por qué no sale una credencial extra.

## ¿Por qué?

Una repetición reemplaza instrucciones copiadas; el contador dice cuántas vueltas ya terminaste.

## ¿Para qué?

Sirve para contar entregas cuando conoces la cantidad solicitada.

## ¿Cómo?

Antes de la primera vuelta, `entregadas` vale 0. Antes de cada nueva vuelta se vuelve a comprobar el límite. El contador aumenta después de entregar, así que siempre representa lo que ya hiciste.

![Recorrido de ejemplo: Cantidad 3; Contador 0 → 1 → 2 → 3; 3 entregas.](../assets/03-recorrido.svg)

Usa papel y lápiz. Las flechas significan «guarda este valor»; cada bloque indentado pertenece a la instrucción anterior.

```text
cantidad ← 3
entregadas ← 0
MIENTRAS entregadas < cantidad:
    Entregar una credencial
    entregadas ← entregadas + 1
MOSTRAR entregadas
```

## ¿Cuándo usarlo?

Úsalo cuando sabes de antemano cuántas veces debes repetir. La cantidad de este ejemplo es un entero no negativo.

## Pruébalo tú

Cambia la cantidad a 0 y a 1. Simula cada vuelta anotando `entregadas` antes y después.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** Con 0 no hay vueltas; con 1 hay una; con 3 hay tres.

</details>

## Un paso más

Con `<=`, cuando ya entregaste 3 de 3 todavía entrarías una vez más.

**Para consultar:** [Diccionario de algoritmos del NIST](https://xlinux.nist.gov/dads/HTML/algorithm.html)

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Entrega cinco vasos, traza el contador antes/después. **Aceptación:** Construye una tabla con el contador inicial y posterior a cada entrega; verifica que el total corresponde a las vueltas realizadas.

### Intermedia · transfiere

Envasa 0 y 2 bolsas; escribe el pseudocódigo y prueba ambos. **Aceptación:** Escribe el algoritmo y registra para ambas cantidades la condición inicial, las vueltas y el resultado final.

### Difícil · decide

Un dispensador usa contador inicial 1, condición < cantidad y entrega antes de incrementar; diagnostica con cantidad 1 y 3. **Aceptación:** Detecta el primer estado incorrecto con cada cantidad y corrige el significado del contador inicial sin sumar vueltas sobrantes.

**Diagnóstico:** Si hay una vuelta de más o no termina, verifica límite e incremento juntos.

[Pistas graduales](../practicas/03-pistas-3-0.md) · [Rectifica tu solución](../practicas/03-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: explica qué decisión tomaste; registra ninguna ayuda, una pista, varias o solución consultada.
- 24 horas: repite el reto fácil con un dato o nombre distinto.
- 7 días: combina el caso intermedio con condición y límite inclusivo.
- 30 días: resuelve otro caso difícil con datos ficticios y explica los límites del método.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.
