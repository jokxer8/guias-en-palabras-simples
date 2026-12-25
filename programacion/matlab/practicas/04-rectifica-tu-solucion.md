# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-decisiones-y-ciclos.md) · [Pistas](04-pistas.md)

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
