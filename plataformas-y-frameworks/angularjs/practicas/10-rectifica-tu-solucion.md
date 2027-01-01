# Rectifica tu solución · capítulo 10

[← Regresa al capítulo](../capitulos/10-inyeccion-providers-y-decoradores.md)

Compara tu razonamiento, localiza el error y repite con datos diferentes. Anota qué cambió y por qué.

## Práctica 1

Zona Este y turno Noche; variante zona Noche y turno Este. La lista define la posición de los argumentos: escribe ['ZONA','TURNO',function(z,t){...}] o invierte de manera consistente nombres y posiciones. Con Oeste/Mañana deben resultar zona Oeste, turno Mañana. Cambiar solo la escritura de los registros no corrige una anotación invertida.

## Práctica 2

En config, mensaje es nombre del servicio, no el del proveedor. Solicita ['mensajeProvider', function(m){ m.cambia('Urgente'); }] y en controlador solicita mensaje. Con configuración texto Urgente, sin ella General. Repite en módulo nuevo con cambia('Revisar'): texto Revisar. No intentes editar el servicio antes de construirlo.

## Práctica 3

A correcto [Cat] Revista, B correcto [Cat] Mapa, ambos defectuosos [Cat] Libro. Repara con $delegate.texto = '[Cat] ' + $delegate.texto; y devuelve $delegate. Tercer caso sin selección: ambos [Cat] Libro, no distingue el error. Repite con categoria Cómic: [Cat] Cómic prueba que el texto existente se preserva. No sustituyas el proveedor ni su configuración.
