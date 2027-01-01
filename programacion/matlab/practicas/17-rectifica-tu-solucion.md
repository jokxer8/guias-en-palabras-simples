# 17 · Rectifica tu solución

[← Capítulo](../capitulos/17-practicas-intermedias.md) · [Capítulos](../capitulos/README.md)

Consulta después del intento.

<details>
<summary>Reto Fácil · Respuesta y razonamiento</summary>

Inicial [4 3], después [4 2]. Usar >2 excluye el nuevo 2; usar <4 pierde 4. Corrige a límites inclusivos, vuelve a comparar con el ciclo. Reintento [2 1 4 3 5]→[2 4 3].

Modelo: `v=[1 4 3 0 5]; seleccion=v(v>=2 & v<=4);` Para contrastar, inicia `alternativa=[];` y recorre `for i=1:length(v)`; si `v(i)>=2 && v(i)<=4`, agrega `alternativa=[alternativa v(i)];` y cierra ambos bloques con end. Sustituye la tercera posición y vuelve a ejecutar ambas reglas; no reutilices la lista acumulada.

</details>

<details>
<summary>Reto Intermedia · Respuesta y razonamiento</summary>

Ambas áreas 12: los promedios coinciden. trapz(v) da 6. Contraprueba v=[1 5 3] con los tiempos iniciales: 3+12=15; con los nuevos:6+8=14. Corrige trapz(t,v) si el área no cambia. Reintento t=[0 3],v=[2 4]→9.

Guion: `t=[0 1 4]; v=[1 5 1]; plot(t,v); disp(trapz(t,v));` Después `t=[0 2 4]; plot(t,v); disp(trapz(t,v));` y comprueba la contraprueba con v final 3.

</details>

<details>
<summary>Reto Difícil · Respuesta y razonamiento</summary>

A suma8,3 filas, promedio8/3; B suma4,2 filas, promedio2; luego B suma4,3 filas, promedio4/3. Eliminar ceros daría 4 y 4, falla. Corrige la máscara para filtrar sala, no cantidad. Reintento agrega A,0: A8/4=2.

Guarda filas indicadas en `medidas.csv`; `T=readtable("medidas.csv","TextType","string");` usa `a=T.Cantidad(T.Sala=="A"); b=T.Cantidad(T.Sala=="B");` y muestra `sum(a),length(a),sum(a)/length(a)` y los equivalentes de b. Añade la fila en una copia y vuelve a leer.

</details>

<details>
<summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h [1 2 3]; 7 días 8+3=11; 30 días suma15 y conteo3, media5.

</details>

**Nuevo intento:** aplica el cambio y conserva evidencia de autonomía y entorno.
