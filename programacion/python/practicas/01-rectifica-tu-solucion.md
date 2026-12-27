# Rectifica tu solución · Python 01

[← Volver a la práctica](../capitulos/01-ejecuta-tu-primer-programa.md) · [Pistas](./01-pistas.md)

Consulta la propuesta después de resolver. Puedes usar otros nombres y estructuras si respetan los requisitos. Ejecuta y compara cada caso con tu predicción. Una solución vista no demuestra autonomía: vuelve a intentar otro caso sin ayuda.

## Fácil · Cartel de bienvenida

~~~python
print("Bienvenido a la biblioteca")
~~~

Sale `Bienvenido a la biblioteca`. Las comillas delimitan, pero no se imprimen.


## Intermedia · Dos avisos

~~~python
print("Sala abierta")
print("Respeta el silencio")
~~~

Salen `Sala abierta` y `Respeta el silencio`, en ese orden, una por línea; cada llamada completa produce su línea.


## Difícil · Diagnóstico de cartel

~~~python
print("Sala cerrada")
~~~

El anterior es sintácticamente inválido; Python interpreta palabras sin comillas como código, no como un mensaje literal. Lee `SyntaxError`, comprueba el archivo y línea, delimita el texto, guarda y vuelve a ejecutar.

**Rectificación:** conserva resultado observado, explicación de discrepancias y corrección. Si tu respuesta no cumple un requisito, cambia una cosa y vuelve a comprobar. Validación: 4 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Si el cartel todavía produce SyntaxError, comprueba si la línea contiene dos comillas y un par de paréntesis; prueba en otra copia print("Lectura lista") y predice la única línea.
