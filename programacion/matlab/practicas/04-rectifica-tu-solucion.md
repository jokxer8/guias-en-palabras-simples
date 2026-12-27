# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-decisiones-y-ciclos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~matlab
datos = [2 4 6];
contador = 0;
for i = 1:3
    if datos(i) >= 4
        contador = contador + 1;
    end
end
disp(contador)
~~~
El 2 no cumple, 4 y 6 sí; contador esperado 2. Si usas >, obtienes 1 y pierdes la frontera.

**Si tu intento falla:** Si usas > en lugar de >= faltará el valor 4.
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

**Si tu intento falla:** Al cambiar el 20 por 22, debe aumentar una unidad, no 22.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~matlab
datos = [0 3 5 3];
mayores = 0;
iguales = 0;
for i = 1:4
    if datos(i) > 3
        mayores = mayores + 1;
    end
    if datos(i) == 3
        iguales = iguales + 1;
    end
end
disp(mayores)
disp(iguales)
~~~
El 5 incrementa mayores una vez; aparecen dos 3, por eso iguales=2. Sustituye datos por [0 0 0 0] y ejecuta de nuevo incluyendo inicializaciones: ambos contadores quedan 0. Si no los reinicias conservas una cuenta del caso anterior.

**Diagnóstico orientativo:** Se cuenta también el 3 cuando el umbral es exclusivo: compara `>` frente a `>=`.

**Si tu intento falla:** No cuentes los 3 entre los estrictamente mayores; un solo contador impediría distinguir ambos.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Cuenta los valores >=5 en [4 5 7] con contador. Conserva tu predicción y registra qué ocurrió.
