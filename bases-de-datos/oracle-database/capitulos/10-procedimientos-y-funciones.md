# 10 · Procedimientos y funciones

[← Capítulo 09](09-decisiones-bucles-y-colecciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 11](11-cursores-y-procesamiento-por-lotes.md)

## Antes de empezar: recupera y anticipa

En una tienda se calcula una tarifa de envío varias veces. Si copiamos la fórmula en cada lugar será difícil corregirla. Un subprograma es una pieza con nombre que podemos invocar varias veces. Una función devuelve un valor; un procedimiento suele ejecutar una acción, por ejemplo mostrar el importe. Hoy definiremos ambos dentro de un bloque, sin crear objetos permanentes ni tocar tablas.

Recupera [bloques y variables](08-bloques-plsql-y-variables.md) y [decisiones](09-decisiones-bucles-y-colecciones.md): ¿cómo se asigna una variable a un valor calculado y cómo se distingue una condición inclusiva? Usa un editor SQL conectado a Oracle de laboratorio autorizado con DBMS_OUTPUT habilitado (en SQL*Plus, SET SERVEROUTPUT ON y / al final); si no existe, sigue las llamadas sobre papel.

## Las piezas antes de escribir código

- Un parámetro es un nombre que recibe un dato en cada llamada. En `FUNCTION doble(p IN NUMBER) RETURN NUMBER IS`, p es la entrada de tipo NUMBER; IN indica que la rutina recibe el dato, RETURN NUMBER anuncia el tipo que devuelve. IS inicia la especificación de su cuerpo; BEGIN y END delimitan instrucciones.
- `RETURN p * 2;` entrega el resultado y termina la función. El asterisco multiplica; el signo menos resta; < compara estrictamente menor y >= mayor o igual. Asigna el resultado en el bloque externo con `resultado := doble(3);`. La función no tiene que mostrar nada.
- `PROCEDURE mostrar(p IN NUMBER) IS` declara una rutina sin valor de retorno. Al invocar `mostrar(resultado);` se ejecutan sus instrucciones. Las comas separan parámetros o valores cuando hay varios, por ejemplo `f(a IN NUMBER, b IN NUMBER)` y `f(2,3)`; el orden debe corresponder.
- Declara primero las variables externas, luego los subprogramas locales y finalmente BEGIN del bloque principal. Dentro de la rutina, el nombre del parámetro representa el argumento de esa llamada. Otro llamado recibe su propio valor. `END nombre;` cierra la rutina identificada; el procedimiento se llama después de su declaración.
- DBMS_OUTPUT.PUT_LINE muestra un valor, pero no lo devuelve a quien llama. `||` concatena y TO_CHAR convierte números a texto, como en capítulo 08. El resultado de una función puede alimentar otro cálculo.
- Los subprogramas locales solo viven durante este bloque. Oracle también admite rutinas guardadas en esquemas y paquetes, con permisos y dependencias; aquí no usamos CREATE ni concedemos permisos. El modo OUT e IN OUT son panorama, no necesarios.

## Observa, predice y comprueba

Antes de abrir el resultado, registra una predicción del ejemplo y el motivo. Si no tienes el entorno indicado, traza las instrucciones sobre papel; no registres esa traza como ejecución.

Una tarifa cuesta 30 por caja, con cargo fijo de 20 si hay menos de 3 cajas. Invocamos la función para 2,3 y5; predice cada importe y lo que hará el procedimiento. Observa primero la función, después la acción de mostrar, después las tres llamadas.

```sql
SET SERVEROUTPUT ON
DECLARE
    importe NUMBER;
    FUNCTION tarifa(p IN NUMBER) RETURN NUMBER IS
    BEGIN
        IF p < 3 THEN
            RETURN p * 30 + 20;
        END IF;
        RETURN p * 30;
    END tarifa;

    PROCEDURE mostrar(p IN NUMBER) IS
    BEGIN
        DBMS_OUTPUT.PUT_LINE('Importe: ' || TO_CHAR(p));
    END mostrar;
BEGIN
    importe := tarifa(2);
    mostrar(importe);
    importe := tarifa(3);
    mostrar(importe);
    importe := tarifa(5);
    mostrar(importe);
END;
/
```
<details><summary>Resultado esperado y recorrido de llamadas</summary>

Importe: 80; Importe: 90; Importe: 150 (cada mensaje en una línea). Cuando p=2 la primera rama devuelve 80 y termina; en 3 y 5 llega a la segunda sentencia RETURN. El procedimiento muestra esos valores; no recalcula la tarifa. La variable importe se reemplaza en cada llamada.

</details>

<details><summary>Recorrido visual tras tu predicción</summary>

![Entrada por parámetro → Función retorna → Procedimiento muestra](../assets/10-recorrido.svg)

</details>

Cambia una llamada a 4: predice antes de ejecutar. El cálculo está definido en un solo lugar. La tarifa trata cantidades positivas enteras como requisito de este ejercicio, no acepta pedidos reales ni implementa aún validación de argumentos. Si la salida en 3 es 110, comprueba si usaste <= en lugar de <. Si intentas asignar el resultado de mostrar, el compilador rechazará esa expresión porque el procedimiento no devuelve número. Repara llamándolo como sentencia independiente; vuelve a probar los tres casos.

Usa una función para reglas de cálculo reutilizables y un procedimiento para acciones. No confundas imprimir con retornar, ni crear una rutina local con desplegarla para otros usuarios.

## Tres retos independientes

Trabaja con los datos ficticios de cada reto, sin reutilizar el estado de otro. Anota tu predicción antes de consultar las ayudas. Conserva el código o traza, resultado observado (si hay motor), y explicación de la decisión.

### Fácil

Una copia cuesta 8 pesos. Implementa una función local con parámetro número de copias positivo entero que devuelva el costo y prueba 1,4 y 6. Usa el resultado para sumar 2 pesos de envoltura en el bloque principal antes de mostrarlo. Entrega el bloque y las tres salidas; la función debe devolver costo antes de sumar envoltura, no solo imprimir.

### Intermedia

El alquiler de material cuesta 15 pesos por unidad, más 10 si alquilas menos de 4. Escribe función local precio y procedimiento mostrar; invócalos con 3,4,7. Entrega tres resultados y explica qué responsabilidad queda en cada rutina. Aceptación: se calcula con un único cuerpo, cargo solo para cantidades inferiores y salida desde procedimiento.

### Difícil

Dos estudiantes diseñan una función para aplicar una subvención fija de 12 a un costo que llega a 40 pesos o más por material. Evalúa tres costos positivos 35,40,58; una función devuelve el costo a pagar con la subvención antes de añadir el cargo fijo de transporte de 5 en el bloque principal. Implementa también procedimiento de salida. Repite una llamada a 35 después de la de 58 para comprobar independencia. Entrega cuatro resultados, y explica cómo detectar una implementación que devuelve la tarifa correcta solo para el límite exacto o que imprime en vez de devolver.

[Pistas progresivas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra tu autonomía de 0 a 4: 0 aún no resuelvo; 1 necesito la solución; 2 varias pistas; 3 una pista; 4 sin ayuda y puedo explicar y comprobar. No es una nota sobre 100; si falta el motor, mantén la ejecución pendiente. Repite el caso si necesitaste ayuda.

- **24 h:** Escribe una función que multiplica por 7; prueba entradas 2 y 5 y explica qué retorna.
- **7 días:** Regla: 10 por entrada más 5 si menos de 4; crea función y procedimiento para cantidades 2,4,6.
- **30 días:** Costos 20,25,34,20: descuento 10 a partir de 25, y suma cargo 3 fuera de función. Distingue igualdad de valor superior y repetición de llamada.

La [rectificación](../practicas/10-rectifica-tu-solucion.md) incluye claves de recuperación; no la abras hasta intentar. Estás en el módulo siguiente a 05–08; su [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-3) se intenta después de completar el [capítulo 12](12-excepciones-registros-de-error-y-paquetes.md), no antes.

**Validación documental:** fuentes oficiales cotejadas; ejecución real en el motor pendiente. El [registro de diseño](../practicas/10-rectifica-tu-solucion.md#contraprueba-de-diseño) distingue las trazas y la contraprueba del autor de una ejecución técnica. Aprendizaje con personas no medido.

[Subprogramas PL/SQL](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/plsql-subprograms.html)

[← Capítulo 09](09-decisiones-bucles-y-colecciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 11](11-cursores-y-procesamiento-por-lotes.md)
