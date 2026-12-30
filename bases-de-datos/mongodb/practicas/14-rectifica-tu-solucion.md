# 14 · Rectifica tu solución

[Regresa al enunciado](../capitulos/14-copia-restauracion-y-actualizacion.md)

Expectativas razonadas; no son salidas de un motor. Contrasta antes de abrir el siguiente reto.

## Fácil

Dos y dos; falta 8, sobra 9; rechaza. Variante: destino 7/rojo,8/verde: falla por valor.

## Intermedia

No. IDs coinciden, tipo del 12 difiere e índice sigue pendiente. Variante: 12/4 numérico pero índice pendiente; datos coinciden, validación integral no.

## Difícil

Inventariar versiones/FCV y ruta compatible; copiar de manera coherente y preservar volcado; restaurar en instancia desechable y comparar IDs/tipos/metadatos/consultas; probar actualización aislada y repetir verificaciones antes de considerar cambio real autorizado. Sin ruta documentada no avanzar. Variante: ruta confirmada pero copia no probada, no avanzar.

## Recuperación después del intervalo

- 24 h: No; compara identidad.
- 7 días: No; falta verificar metadatos.
- 30 días: Confirmar compatibilidad, probar recuperación aislada, probar actualización; no proceder en producción.

## Contraprueba de diseño

[Verificador de diseño compartido 13–14](verificar_13_14.py). Es un modelo de decisiones y datos ficticios, no ejecuta el motor. La comprobación positiva, el cambio de regla y su restauración deben distinguirse de una prueba del servicio real.
