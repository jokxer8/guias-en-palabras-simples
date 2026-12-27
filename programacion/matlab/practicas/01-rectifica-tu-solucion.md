# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-entorno-y-primer-calculo.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~matlab
bandejas = 4;
unidades = 6;
total = bandejas * unidades;
disp(total)
~~~
Guarda como bandejas.m. Ejecuta y espera 24; cambia bandejas a 0, guarda y vuelve a ejecutar sin cambiar fórmula. Espera 0. El cero es dato válido, no fallo de multiplicación.

**Si tu intento falla:** No escribas 24 fijo, el cero debe cambiar el resultado.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~matlab
total = 3 * 9;
disp(total)
~~~
Sale 27. Al sustituir 3 por 0, sale 0. La fórmula sigue siendo multiplicar la cantidad de cajas por las unidades de cada caja.

Compara ambas salidas del caso anterior con las tuyas y fundamenta la primera diferencia observada.

**Si tu intento falla:** Si cambias unidades en vez de cajas, ya no compruebas el caso pedido aunque también pueda dar cero.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~matlab
paquetesA = 2;
unidadesA = 8;
paquetesB = 3;
unidadesB = 5;
subtotalA = paquetesA * unidadesA;
subtotalB = paquetesB * unidadesB;
total = subtotalA + subtotalB;
disp(total)
~~~
Los productos son 16 y 15, total 31. Cambia paquetesA a 0 y vuelve a ejecutar el mismo archivo: 0 + 15 = 15. Si ves 31 revisa archivo guardado y ejecutado antes de cambiar la fórmula.

**Diagnóstico orientativo:** El editor contiene el archivo pero la ventana muestra resultado viejo: guarda y ejecuta el archivo correcto.

**Si tu intento falla:** Si se mantiene 31 tras editar, confirma guardado y nombre del archivo; no ajustes total manualmente.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Calcula en un .m cinco bandejas de cuatro unidades y cambia bandejas a cero. Conserva tu predicción y registra qué ocurrió.
