# 04 · Decisiones y ciclos

[← Capítulo 03](03-operadores-y-dimensiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Funciones y ayuda

**Meta:** Clasificar números y recorrer datos.

## Antes de escribir: una regla que se repite

Una tienda revisa tres estantes con 8, 2 y 4 artículos. Quiere saber cuántos estantes necesitan reposición cuando tienen menos de cinco artículos.

- Una **condición** compara valores y produce verdadero o falso. `<` significa menor que; `>=` significa mayor o igual; `==` comprueba igualdad, distinto de `=` que asigna un valor.
- `if` ejecuta un bloque cuando la condición es verdadera. `elseif` prueba otra condición si la anterior fue falsa; `else` cubre el caso restante. `end` cierra el bloque.
- Un **ciclo** repite instrucciones. `for i = 1:3` recorre índices 1, 2 y 3; los dos puntos generan una secuencia por pasos de uno. Cada vuelta asigna a i el índice siguiente. `end` cierra también el ciclo. Indentar (dejar espacios al comienzo) hace visible qué instrucciones pertenecen a cada bloque.
- `contador = contador + 1` toma el valor anterior del contador, suma uno y guarda el nuevo. Los paréntesis de `stock(i)` consultan el índice i del vector fila que ya conocemos.
- `while` repite mientras una condición sea verdadera; exige cambiar las variables que controlan la condición para evitar un ciclo interminable.

### ¿Por qué?

La misma regla aplicada a cada estante evita repetir código y mantiene el criterio uniforme.

### ¿Para qué?

Para contar casos que necesitan atención y distinguir decisiones de recorridos.

![Cantidad, condición y contador de faltantes](../assets/mapa-04.svg)

### ¿Cómo?

**1.** Haz la cuenta a mano. Los valores 2 y 4 están por debajo de 5; esperas dos estantes.

**2.** Crea `reposicion.m` en el editor, en tu carpeta de práctica. Inicializa el contador y recorre tres posiciones.

~~~matlab
stock = [8 2 4];
contador = 0;
for i = 1:3
    if stock(i) < 5
        contador = contador + 1;
    end
end
disp(contador)
~~~

Ejecuta Run. Esperas 2. La vuelta 1 no suma; la vuelta 2 suma 1 y la vuelta 3 añade otro.

**3.** Cambia el último 4 por 5. Como 5 no es menor que 5, esperas 1. Prueba con `[5 5 5]`: esperas cero.

**4.** En un archivo distinto prueba una clasificación de una sola cantidad; si está bajo el límite, muestra 1; en caso contrario, 0.

~~~matlab
cantidad = 5;
if cantidad < 5
    disp(1)
else
    disp(0)
end
~~~

Esperas 0. Si omites un `end`, el editor debe señalar un bloque incompleto. Si cambias el rango a `1:4` en el primer programa, el índice 4 no existe: revisa juntos datos y rango.

### ¿Cuándo usarlo?

Cuando cada dato puede necesitar una decisión. Si conoces de antemano cuántas posiciones recorres, un `for` es adecuado. Si solo conoces la condición de parada, considera `while`.

### Práctica

Registra cuatro temperaturas ficticias `[19 22 25 20]`. Cuenta cuántas son iguales o mayores que 22. Cambia el 20 por 22 y comprueba el caso límite.

[Ver pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con documentación oficial de MATLAB R2026b. Ejecución pendiente: las salidas son resultados esperados, no pruebas ejecutadas.

Fuentes: [if](https://www.mathworks.com/help/matlab/ref/if.html) · [for](https://www.mathworks.com/help/matlab/ref/for.html) · [while](https://www.mathworks.com/help/matlab/ref/while.html).

[← Capítulo 03](03-operadores-y-dimensiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Funciones y ayuda
