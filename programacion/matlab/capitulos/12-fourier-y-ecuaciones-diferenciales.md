# 12 · Fourier y ecuaciones diferenciales

[← Capítulo 11](11-interpolacion-e-integracion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 13 · Archivos, agrupación y datos grandes](13-archivos-agrupacion-y-datos-grandes.md)

**Meta:** Distinguir una frecuencia de una evolución temporal y seleccionar una comprobación numérica apropiada.

### Antes de continuar

Retoma [funciones](05-funciones-y-ayuda.md), [vectores](02-variables-matrices-e-indices.md), [gráficas](08-graficas-2d-y-subgraficas.md) e [intervalos](11-interpolacion-e-integracion.md). MATLAB real es opcional para razonar; conserva resultados previstos separados. Recupera: ¿qué significa el tiempo entre muestras?

## Antes de escribir

Un monitor registra la vibración de una mesa y un tanque registra su volumen. Una señal se repite; el volumen cambia según una regla. Son preguntas distintas.

- Frecuencia es cuántas vueltas completas ocurren por segundo (Hz). Una muestra cada cuarto de segundo implica Fs=4 muestras/s. Si tienes N=4 muestras, las frecuencias de los índices iniciales de la FFT son 0, 1 y 2 Hz: en general (índice MATLAB−1)×Fs/N. `fft(s)` calcula coeficientes complejos de frecuencia, `abs` permite comparar sus magnitudes. El primer coeficiente resume la componente constante; para señales reales el extremo final representa la frecuencia negativa reflejada. Solo examinaremos 1:3 de estos cuatro coeficientes, incluyendo Nyquist (2 Hz); no interpretamos magnitud bruta como amplitud física. No puedes distinguir frecuencias arbitrariamente altas con muestras insuficientes.
- Una ecuación diferencial describe cuánto cambia algo por unidad de tiempo. Si un tanque ideal comienza con 3 litros y gana 2 L/min, y'=2, entonces y(t)=3+2t. En `@(t,y) 2`, @ crea una función anónima, (t,y) son parámetros de tiempo y estado requeridos por el solucionador aunque esta regla constante no los utilice. `[t,y] = ode45(funcion,[inicio fin],valorInicial)` devuelve tiempos seleccionados por el método y valores aproximados; `end` dentro del índice selecciona el último. No presupongas número de puntos.
- El propósito de ode45 es aproximar soluciones no rígidas; nuestro ejemplo tiene solución exacta conocida para contrastar. La salida no se acepta por apariencia de gráfica: verifica estado inicial/final y sentido del cambio.

### ¿Por qué y para qué?

Contrasta las dos preguntas del caso: medir una magnitud y calcular otra requiere una regla explícita.

## Del ejemplo a una hipótesis

**Predice primero:** Predice primero qué frecuencia domina en [1 0 -1 0] y si un tanque que parte de 3 llega a 7 al minuto 2.

<details>
<summary>Ejemplo guiado: contrastar, explicar y modificar</summary>

~~~matlab
s = [1 0 -1 0];
magnitud = abs(fft(s));
disp(magnitud(1:3))
[t,y] = ode45(@(t,y) 2,[0 2],3);
disp(y(1))
disp(y(end))
~~~

Las magnitudes son [0 2 0], por tanto domina 1 Hz. La señal [1 -1 1 -1] cambiaría las magnitudes a [0 0 4] (2 Hz), no basta identificar el máximo sin convertir su índice. La ecuación del tanque da aproximadamente 3 y 7. Cambia solo la tasa a -1: llega aproximadamente a 1; restaura 2 y compara. Para contraste numérico de esta regla lineal, admite error absoluto menor de 0.001; no supongas exactamente la misma cantidad de pasos en cada ejecución.

![Señal · Muestras regulares · Frecuencia · FFT y eje Hz · Evolución · Tasa y estado inicial](../assets/mapa-12.svg)

</details>

### ¿Cuándo usarlo?

Utiliza estas técnicas cuando los datos y supuestos están definidos; no afirmes precisión de mediciones que no realizaste ni supongas que un método numérico elimina errores.

### Prácticas independientes

Registra predicción antes de consultar ayudas; entrega un archivo o una traza con tus decisiones, pruebas y límites.

#### 1 · Fácil

Para Fs=4 y N=4 compara s=[2 0 -2 0] y s=[2 -2 2 -2]. Identifica magnitudes iniciales y frecuencia dominante; incluye índice MATLAB.

**Aceptación:** Distingue la frecuencia de la posición del vector incluso si cambia la amplitud.

#### 2 · Intermedia

Un contador inicia en 8, aumenta 3 unidades/min durante cuatro minutos. Usa ode45 y contrasta inicio y fin; después cambia la tasa a -1 y repite.

**Aceptación:** Conserva 8 como valor inicial; comprueba ambas tasas, tolerancia 0.001.

#### 3 · Difícil

Una señal [3 3 3 3] se mide con Fs=4; otra [3 0 -3 0] también. Un depósito aparte comienza en 6 con tasa de 0.5 durante 4 minutos. Decide qué herramienta resuelve cada pregunta: repetición de señal, evolución de depósito. Compara señal constante y alterna; repite el depósito con tasa 0.

**Aceptación:** Justifica componente constante vs 1 Hz; demuestra ambos estados finales, no confundas volumen con caudal.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica una decisión, incluye un error plausible y cómo detectarlo.
- 24 h: Fs=4 y [1 -1 1 -1], predice frecuencia.
- 7 días: y(0)=10, tasa -2, hasta minuto 3; comprueba inicio/fin.
- 30 días: señal [5 5 5 5] con Fs=4 y tanque inicial 5, tasa 0 hasta minuto 2; explica por qué ambos casos constantes requieren herramientas diferentes.

[Ver pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

### Cierre del módulo 3

Resuelve [la evaluación acumulativa del módulo 3](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) sin abrir la rectificación. Demuestra capacidades de los capítulos 09–12, registra ayuda y límites del entorno. Usa la rúbrica de 100 puntos: umbral orientativo 80 y todos los requisitos esenciales; si falla alguno, refuerza desde el capítulo 09. Los repasos acumulativos empiezan después de este cierre. Continúa con [el capítulo 13](13-archivos-agrupacion-y-datos-grandes.md) cuando puedas resolver.

**Comprobación editorial 3.2:** diseño, enunciados y fuentes revisados. Consulta [VALIDACION-2026-12-29](../VALIDACION-2026-12-29.md) para distinguir pruebas y límites; validación pedagógica con estudiantes pendiente.

Fuentes: [fft](https://www.mathworks.com/help/matlab/ref/fft.html) · [ode45](https://www.mathworks.com/help/matlab/ref/ode45.html).

[← Capítulo 11](11-interpolacion-e-integracion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 13 · Archivos, agrupación y datos grandes](13-archivos-agrupacion-y-datos-grandes.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Si falta entorno registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
