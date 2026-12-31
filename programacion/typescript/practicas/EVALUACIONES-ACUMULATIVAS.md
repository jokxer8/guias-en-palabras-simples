# Evaluaciones acumulativas · TypeScript desde cero

[← Capítulos](../capitulos/README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Resuelve con un archivo o esquema propio, antes de abrir [criterios de rectificación](EVALUACIONES-RECTIFICACION.md). Combina los conceptos de cuatro capítulos; entrega casos ejecutados o predicciones claramente marcadas, un error diagnosticado y explicación de tus decisiones.

<a id="modulo-1"></a>

## Módulo 1

[Regresar al capítulo 04](../capitulos/04-condiciones-uniones-null-y-estrechamiento.md) · [Refuerzo desde 01](../capitulos/01-entorno-y-primer-programa.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-1) · [Continuación recomendada](../capitulos/05-funciones-y-retorno.md).


**Control de entregas · capítulos 01–04**

Declara nombre «Guantes», cantidad 3, precio 8 y lista [3,1,0]; muestra el total y segunda posición. Prueba también cantidad cero. Usa una unión para distinguir registro numérico 0 y 5, null y «cerrado»: muestra doble solo para número, texto tal cual y aviso para null. Entrega archivo TS y registro de diagnóstico de una asignación de texto a number. Si confundes cero con ausencia, el caso 0 debe fallar.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra ayuda (0–4 o solución). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

<a id="modulo-2"></a>

## Módulo 2

[Regresar al capítulo 08](../capitulos/08-genericos.md) · [Refuerzo desde 05](../capitulos/05-funciones-y-retorno.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-2) · [Continuación recomendada](../capitulos/09-enumeraciones-y-guardas.md).


**Reservas de material · capítulos 05–08**

Crea interfaz Reserva con nombre (texto), duracion (minutos, número entero no negativo) y confirmada (Boolean). Calcula minutos cobrables con una función: una reserva confirmada cobra todos sus minutos; sin confirmar cobra cero. Clase Tarifa guarda precio por minuto de 2 unidades monetarias, clase Cobro compone la reserva y tarifa; método importe() multiplica minutos cobrables por precio. Añade selector genérico para conservar una reserva si recibe false, sustituirla si recibe true. Prueba A,5,true; B,0,true; C,8,false y D,8,true. Usa tarifa alternativa de 3 con A, además del precio 2, para detectar una constante fija. Prueba selector false y true entre A y D, y otro con números 5 y 7. Si omites confirmada, el caso C debe fallar; si omites composición de tarifa, el caso alternativo debe fallar. No se exige todavía validar entradas negativas; están fuera del contrato de esta actividad.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra ayuda (0–4 o solución). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

Vuelve a resolver un caso del módulo en 7 días y uno nuevo en 30 días. No se declara dominio profesional o aprendizaje demostrado hasta evaluación real.

**Evaluación acumulativa:** utiliza la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) de 100 puntos; 80 es un umbral orientativo solo si se cumplen los requisitos esenciales. Registra autonomía formativa por separado (0–4) y entorno pendiente; una nota no reemplaza prueba independiente.

<a id="modulo-3"></a>

## Módulo 3

[Regresar al capítulo 12](../capitulos/12-dependencias-y-tipos-declarados.md) · [Refuerzo desde 09](../capitulos/09-enumeraciones-y-guardas.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-3) · [Próximo tramo 13](../capitulos/13-compilacion-y-panorama-web.md).

**Central de pedidos · capítulos 09–12.** En una carpeta desechable reutiliza la estructura de archivos del capítulo 12, con una dependencia lib/tarifa.js que exporta tarifa(n) y retorna 3*n+2; escribe su .d.ts numérico. En src/main.ts define enum Estado { Abierto = "abierto", Cerrado = "cerrado" } y función cobrar(n:number|null,estado:Estado):string: si cerrado devuelve "cerrado"; si abierto y n es null, "sin dato"; si abierto y número devuelve tarifa(n) como texto. Registra predicción para (0,Abierto), (4,Abierto), (null,Abierto), (4,Cerrado) y (null,Cerrado). Usa tsconfig del capítulo 12 para compilar. En copia limpia intenta tarifa("4") y registra diagnóstico previsto/real, sin ejecutar salida anterior. Restaura y prueba una versión JS que omite +2; detecta por salida. Restaura y revalida.

**Entregable esencial:** archivos, reglas estrictas, contrato e importación coherentes, cinco resultados, evidencia del error de tipos y variante numérica; no aceptar cero como falta, prioridad invertida de cerrado, o tarifa duplicada. Ayuda permitida: fuentes de sintaxis y estructura del capítulo, no clave. Sin tsc, describe los diagnósticos previstos sin certificarlos. Repasos tras cierre: 24 h usa (2,Abierto); 7 días cambia tarifa a 4*n+1; contrasta 0 y 2; 30 días una dependencia retorna string en vez de number, explica qué capas revisar y prueba tipos observados.

Si te atascas, usa las [pistas graduales del módulo 3](EVALUACIONES-PISTAS.md) una por una y registra la ayuda.

Aplica los siete criterios discretos de la rúbrica y el umbral orientativo 80/100 además de todos los esenciales; registra autonomía 0–4 por separado, no califiques ejecución faltante.

<a id="modulo-4"></a>

## Módulo 4 · Capítulos 13–15

[Regresar al capítulo 15](../capitulos/15-depuracion-y-pruebas.md) · [Refuerzo desde 13](../capitulos/13-compilacion-y-panorama-web.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Pistas](EVALUACIONES-PISTAS.md#modulo-4) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-4) · [Continuación](../capitulos/16-practicas-faciles.md).

Un club presenta reservas en una página. Reutiliza Ficha y conEtiqueta del capítulo 14; crea fichas con valores 0 y 6 y distingue total de etiqueta. Cambia solo etiqueta a "Reservas: " y comprueba ambos totales. Razona un elemento de página con id resumen presente y otro ausente: el capítulo 13 enseña getElementById y guardia null; escribe cómo mostrar la etiqueta sin acceder al elemento ausente. Una regla acepta 1–6 reservas inclusive: diseña pruebas para 0,1,4,6,7 y detecta el mutante <6. Explica por qué un decorador que duplica total no sirve y por qué tsc debe comprobar tipos antes de ejecutar JS; no requiere decorador real, empaquetador ni navegador. Entrega predicciones, decisiones y estados; ayuda permitida documentación oficial, no clave. Repasos al cierre: 24 h ficha ampliada de 3; 7 días elemento ausente con ficha de 0; 30 días límite 2–4 y datos 1,2,3,4,5, decide prueba de compilación independiente.

**Criterios esenciales:** resuelve cada caso indicado, incluye decisiones, caso defectuoso y restaurado, sin datos ocultos ni afirmaciones de ejecución no efectuada. Aplica rúbrica 80/100 orientativo más esenciales; registra autonomía 0–4 por separado y entorno.
