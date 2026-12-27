# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-crea-tu-primer-programa.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dentro de `Sub Main()` del proyecto de consola del capítulo:

~~~vb
Console.WriteLine("Turno abierto")
~~~
Turno abierto, sin comillas. Guarda y compila antes de ejecutar; confirma que aparece la línea.

**Si tu intento falla:** No escribas el saludo fuera de comillas: el compilador interpretará nombres.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

La instrucción será `System.Console.WriteLine("Revisión de inventario")`. Debe salir una línea sin comillas. Si falta la comilla final, el compilador no reconoce el literal completo; vuelve a ponerla y comprueba el nuevo resultado.

**Si tu intento falla:** Si falta comilla, no hay compilación nueva válida; restaura delimitador y vuelve a construir.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dentro de Main:

~~~vb
Console.WriteLine("Recibido")
Console.WriteLine("Cerrado")
~~~
El orden es Recibido, Cerrado. Invierte líneas para que se muestre Cerrado, Recibido. Retira temporalmente la comilla final de "Recibido": registra diagnóstico del compilador, restaura y vuelve a construir; no abras binario anterior tras fallo.

**Diagnóstico orientativo:** El programa viejo sigue apareciendo: verifica proyecto de inicio, compilación y guardado.

**Si tu intento falla:** Si el programa viejo sigue apareciendo, confirma guardado y proyecto seleccionado antes de cambiar código.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Muestra «Aula abierta» en programa nuevo. Conserva tu predicción y registra qué ocurrió.
