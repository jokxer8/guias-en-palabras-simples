# 11 · Interpolación e integración

[← Capítulo 10](10-sistemas-lineales-y-descomposicion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 12 · Fourier y ecuaciones diferenciales](12-fourier-y-ecuaciones-diferenciales.md)

**Meta:** Estimar un valor entre mediciones y aproximar una cantidad acumulada respetando el tiempo entre ellas.

### Antes de continuar

Retoma [vectores](02-variables-matrices-e-indices.md), [funciones](05-funciones-y-ayuda.md) y [gráficas](08-graficas-2d-y-subgraficas.md). Usa MATLAB autorizado si está disponible; si no, realiza los cálculos manualmente. Recupera: ¿cómo se empareja cada instante con su medición?

## Antes de escribir

Un depósito recibe agua a distinta velocidad. El sensor registra caudal en litros/minuto en instantes irregulares. ¿Cuánto entró entre registros? ¿Qué caudal estimaríamos cuando falta una lectura?

- Interpolar significa estimar dentro del intervalo medido. Si a los minutos 0 y 2 el caudal es 2 y 6, la línea entre ellos sube 2 por minuto: en el minuto 1 estimamos 4. No afirmamos haber medido 4. `interp1(t,q,p,'linear')` recibe coordenadas ordenadas distintas, valores correspondientes, punto consultado y método lineal (comillas delimitan el texto del método). Fuera del intervalo no extrapolamos; para estos datos y método MATLAB devuelve NaN (no es un número).
- Integrar aproxima el total acumulado: promedio de los dos caudales por la duración. Entre 0 y 2: (2+6)/2 × 2 = 8 litros. Es el área del trapecio bajo la gráfica; suma uno por intervalo con `trapz(t,q)`. Si omites t, MATLAB supone separación 1, incluso si tu sensor no midió cada minuto.
- Distingue caudal instantáneo (L/min) y acumulación (L). El cálculo supone cambio lineal entre muestras. No sustituye mediciones ni es adecuado si hay saltos bruscos no registrados.

### ¿Por qué y para qué?

Contrasta las dos preguntas del caso: medir una magnitud y calcular otra requiere una regla explícita.

## Del ejemplo a una hipótesis

**Predice primero:** Predice el caudal en 1 y 3 minutos, y cuánto agua entró de 0 a 5.

<details>
<summary>Ejemplo guiado: contrastar, explicar y modificar</summary>

~~~matlab
t = [0 2 5];
q = [2 6 0];
disp(interp1(t,q,1,'linear'))
disp(interp1(t,q,3,'linear'))
disp(trapz(t,q))
~~~

Primero verás 4 y 4; la primera área vale 8, la segunda (6+0)/2×3=9, total 17. Cambia t a [0 1 5], sin cambiar q: el total pasa a 4+12=16. No es correcto sumar q directamente. Prueba `trapz(q)`: 7, diferente de 17 porque se perdió la duración. Restaura los datos originales y compara. Consulta un instante 6 solo para reconocer NaN y no reportarlo como cero.

![Mediciones · Pares tiempo y caudal · Estima · Solo entre muestras · Acumula · Área por intervalo](../assets/mapa-11.svg)

</details>

### ¿Cuándo usarlo?

Utiliza estas técnicas cuando los datos y supuestos están definidos; no afirmes precisión de mediciones que no realizaste ni supongas que un método numérico elimina errores.

### Prácticas independientes

Registra predicción antes de consultar ayudas; entrega un archivo o una traza con tus decisiones, pruebas y límites.

#### 1 · Fácil

Temperatura a horas [0 4 5], valores [10 18 20]. Estima en 2 y 4; decide si 6 se puede interpolar. Entrega cálculo y explicación.

**Aceptación:** Comprueba un punto interior, uno medido y uno fuera de rango; no redondees por cercanía ni inventes fuera de los datos.

#### 2 · Intermedia

Una bomba registra t=[0 1 4] y q=[4 2 6]. Calcula litros totales; repite con t=[0 2 4]. Entrega áreas parciales y unidades.

**Aceptación:** Distingue los dos totales; conserva la duración de cada intervalo.

#### 3 · Difícil

Para un riego, t=[0 2 6], q=[1 5 5]. Estima q en 1 y litros hasta 6. Después el segundo caudal baja a 3: repite ambos resultados. Decide si es posible informar litros hasta 8. Entrega hipótesis, resultados y límites.

**Aceptación:** Detecta si se congeló el primer cálculo o se usó extrapolación; distingue las dos unidades.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica una decisión, incluye un error plausible y cómo detectarlo.
- 24 h: t=[0 3], q=[2 8]; estima q(1).
- 7 días: t=[0 2 5], q=[0 4 2]; calcula el área y contrasta con separación 1.
- 30 días: t=[0 1 5], q=[3 3 1]; el informe pide litros hasta 7 y en los primeros 5 minutos. Decide qué puedes calcular.

[Ver pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Comprobación editorial 3.2:** diseño, enunciados y fuentes revisados. Consulta [VALIDACION-2026-12-29](../VALIDACION-2026-12-29.md) para distinguir pruebas y límites; validación pedagógica con estudiantes pendiente.

Fuentes: [interp1](https://www.mathworks.com/help/matlab/ref/interp1.html) · [trapz](https://www.mathworks.com/help/matlab/ref/trapz.html).

[← Capítulo 10](10-sistemas-lineales-y-descomposicion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 12 · Fourier y ecuaciones diferenciales](12-fourier-y-ecuaciones-diferenciales.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Si falta entorno registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
