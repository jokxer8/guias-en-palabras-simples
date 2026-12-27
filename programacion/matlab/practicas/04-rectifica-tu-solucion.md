# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-decisiones-y-ciclos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

2; empieza contador 0, recorre y aumenta solo si cumple.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~matlab
temperaturas = [19 22 25 20];
contador = 0;
for i = 1:4
    if temperaturas(i) >= 22
        contador = contador + 1;
    end
end
disp(contador)
~~~

Esperas 2. Al cambiar la cuarta temperatura a 22, esperas 3.

Compara con tu predicción y corrige solo lo necesario.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

1 y 2; ambos 0 en el segundo caso. `if` anidado o dos condiciones independientes exclusivas.

**Diagnóstico orientativo:** Se cuenta también el 3 cuando el umbral es exclusivo: compara `>` frente a `>=`.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
