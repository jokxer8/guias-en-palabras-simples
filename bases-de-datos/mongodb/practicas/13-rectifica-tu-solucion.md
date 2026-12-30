# 13 · Rectifica tu solución

[Regresa al enunciado](../capitulos/13-autenticacion-autorizacion-y-tls.md)

Expectativas razonadas; no son salidas de un motor. Contrasta antes de abrir el siguiente reto.

## Fácil

Consulta permitida, inserción denegada por autorización. Si ambas pasan faltó límite de rol. Repite con una actualización: denegada.

## Intermedia

Escritura en taller_lab permitida; lectura en museo_lab denegada. Si ambas pasan se extendió el alcance. Reintenta consultando taller_lab: permitida.

## Difícil

A: TLS; B: autenticación; C: autorización. Una cuarta sesión con certificado confiable, identidad válida y readWrite en inventario_lab puede insertar. Si C pasa, falta control por acción. Reintenta con C consultando: permitido.

## Recuperación después del intervalo

- 24 h: No, autorización insuficiente.
- 7 días: No si no hay otro permiso.
- 30 días: TLS falla; no desactivar verificación.

## Contraprueba de diseño

[Verificador de diseño compartido 13–14](verificar_13_14.py). Es un modelo de decisiones y datos ficticios, no ejecuta el motor. La comprobación positiva, el cambio de regla y su restauración deben distinguirse de una prueba del servicio real.
