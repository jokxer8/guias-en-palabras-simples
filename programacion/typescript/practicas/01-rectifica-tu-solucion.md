# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-entorno-y-primer-programa.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~typescript
console.log("Turno 4");
~~~
Se espera la línea Turno 4. Las comillas delimitan el texto, no forman parte del mensaje; el punto y coma cierra la instrucción.

**Si tu intento falla:** No confundas comillas con caracteres de mensaje; deben delimitarlo.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~typescript
console.log("Listo para practicar");
~~~
Primero aparece el texto sin comillas, paréntesis o punto y coma. Al introducir el punto dentro de las comillas, la salida sí lo incorpora.

Compara ambas salidas del caso anterior con las tuyas y fundamenta la primera diferencia observada.

**Si tu intento falla:** Si el punto queda fuera de comillas no se añade a la frase.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~typescript
console.log("Recibido");
console.log("Cerrado");
~~~
Primero muestra Recibido y después Cerrado. Invierte instrucciones:

~~~typescript
console.log("Cerrado");
console.log("Recibido");
~~~
Ahora Cerrado precede Recibido. Si no ves la inversión, guarda el archivo .ts, confirma comprobación/JS generado y observa el archivo que ejecutas.

**Diagnóstico orientativo:** Un compañero no ve su mensaje actualizado: confirma archivo guardado, salida compilada y comando; no ejecutes JS viejo.

**Si tu intento falla:** No ejecutes JS antiguo después de una compilación que falló; verifica salida del compilador y archivo antes de afirmar que el cambio no funciona.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Muestra «Prueba 6» en un archivo .ts nuevo. Conserva tu predicción y registra qué ocurrió.
