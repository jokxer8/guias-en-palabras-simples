# 09 · Decisiones, bucles y colecciones

[← Capítulo 08](08-bloques-plsql-y-variables.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 10 · Procedimientos y funciones](10-procedimientos-y-funciones.md)

## Antes de empezar: recupera y anticipa

Un taller tiene varias cajas de material: solo se contabilizan las que contienen al menos cuatro piezas. Una decisión decide si una caja cumple; un bucle repite la decisión y una colección guarda los valores durante el bloque. Al final podrás recorrer una colección pequeña y calcular un total condicionado.

Recupera [variables, asignaciones y salida del capítulo 08](08-bloques-plsql-y-variables.md). ¿Qué diferencia hay entre := y =? ¿Qué instrucción muestra el número? Usa una sesión Oracle autorizada de laboratorio con salida DBMS_OUTPUT habilitada; no se crean tablas ni objetos persistentes. En SQL*Plus SET SERVEROUTPUT ON habilita salida y la barra / en línea propia ejecuta el bloque; otros editores tienen su propia acción de ejecutar bloque. Sin Oracle, dibuja los estados y no confundas esa actividad con ejecución.

## Las piezas antes de escribir código

- Una condición como `piezas >= 4` compara dos números: >= significa mayor o igual, > estrictamente mayor, = igualdad. Produce verdadero, falso o desconocido si interviene NULL.
- `IF condición THEN ... ELSE ... END IF;` ejecuta el primer conjunto si la condición es verdadera, en otro caso el alternativo. ELSE es opcional. Los puntos y coma cierran las instrucciones.
- Un bucle `FOR i IN 1..3 LOOP ... END LOOP;` repite el bloque para los enteros 1,2,3. i es el contador local creado por FOR. Los dos puntos juntos (..) indican límites inclusivos, no asignación. El inicio y final deben elegirse de acuerdo con los índices presentes.
- Una colección es como una lista de casillas numeradas del mismo tipo. `TYPE lista IS TABLE OF NUMBER INDEX BY PLS_INTEGER;` define un tipo colección asociativa de números, con claves enteras. `cajas lista;` crea una variable de ese tipo; cada casilla se asigna explícitamente: `cajas(1) := 2;`. Los paréntesis seleccionan el índice. Aún no se ha creado ninguna tabla SQL.
- `total := total + cajas(i);` conserva la suma previa y añade la caja seleccionada. Si no inicializamos total a cero, sumar a NULL sigue dando NULL. Para estos casos llenamos todos los índices 1..3 o 1..4 de forma explícita; no supongas que un arreglo asociativo arbitrario es contiguo. Las colecciones dispersas tienen técnicas específicas (panorama, no exigidas aquí).
- Para conocer otras decisiones, ELSIF añade una alternativa y WHILE repite mientras se cumple una condición; se ilustran más adelante si son necesarios. El reto de hoy usa IF, FOR y las casillas contiguas.

## Observa, predice y comprueba

Antes de abrir el resultado, registra una predicción del ejemplo y el motivo. Si no tienes el entorno indicado, traza las instrucciones sobre papel; no registres esa traza como ejecución.

Primero razona sobre una caja con 4; después extiende a tres cajas. Antes de ejecutar, traza una fila por índice y anota si se suma y total acumulado.
```sql
SET SERVEROUTPUT ON
DECLARE
    piezas NUMBER := 4;
BEGIN
    IF piezas >= 4 THEN
        DBMS_OUTPUT.PUT_LINE('Cuenta');
    ELSE
        DBMS_OUTPUT.PUT_LINE('No cuenta');
    END IF;
END;
/
```
Ahora el total de 3 cajas de tamaños 2, 4, 6:
```sql
SET SERVEROUTPUT ON
DECLARE
    TYPE lista IS TABLE OF NUMBER INDEX BY PLS_INTEGER;
    cajas lista;
    total NUMBER := 0;
BEGIN
    cajas(1) := 2;
    cajas(2) := 4;
    cajas(3) := 6;
    FOR i IN 1..3 LOOP
        IF cajas(i) >= 4 THEN
            total := total + cajas(i);
        END IF;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(total);
END;
/
```
<details><summary>Comprueba tus predicciones</summary>

La caja individual muestra «Cuenta». La colección produce total acumulado 0,4,10; salida 10. Una comparación estricta >4 produciría 6. Un programa que solo cuenta cajas (suma 1) produciría 2, no el número de piezas.

</details>

<details><summary>Recorrido visual tras tu predicción</summary>

![Condición de una caja → Recorre índices → Acumula lo válido](../assets/09-recorrido.svg)

</details>

Repite con la segunda caja 5 y la tercera 4. Predice el total y distingue inclusión de la igualdad. Si no se imprime nada, verifica que el cliente habilitó DBMS_OUTPUT; si el error apunta a NO_DATA_FOUND, revisa que asignaste los índices que recorres. Si la salida es nula, revisa inicialización, y si falta el valor igual al límite, inspecciona el operador.

Usa IF cuando una regla separa entradas y FOR cuando conoces la secuencia finita de casillas. No uses una colección PL/SQL solo para sustituir una consulta SQL que ya agrega filas de una tabla adecuadamente.

## Tres retos independientes

Trabaja con los datos ficticios de cada reto, sin reutilizar el estado de otro. Anota tu predicción antes de consultar las ayudas. Conserva el código o traza, resultado observado (si hay motor), y explicación de la decisión.

### Fácil

Diseña un bloque que muestre «admitida» para una caja con al menos 5 piezas y «no admitida» si no. Prueba por separado con 4,5,7. Entrega código y tres predicciones justificadas; la prueba debe distinguir la igualdad de interior y valor inferior.

### Intermedia

Prepara una colección de cuatro depósitos con 1,3,5,3 unidades. Suma únicamente los depósitos de al menos 3 unidades. Entrega bloque completo, tabla de índices con total acumulado y criterio: cada depósito válido aporta su cantidad, incluso si se repite el mismo valor.

### Difícil

En un arreglo de cuatro pedidos 6,2,4,8 se admiten solo los de 4 a 6 unidades inclusive. Obtén dos números distintos: cantidad de pedidos admitidos y suma de sus unidades. Se permite combinar dos IF anidados: primero el mínimo, dentro el máximo usando <= (menor o igual). Incluye los casos límite e interior: repite con 5 en lugar de 2 y explica el cambio. Entrega dos trazas y bloque; no cuentes dos veces una casilla ni cambies la entrada.

[Pistas progresivas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra tu autonomía de 0 a 4: 0 aún no resuelvo; 1 necesito la solución; 2 varias pistas; 3 una pista; 4 sin ayuda y puedo explicar y comprobar. No es una nota sobre 100; si falta el motor, mantén la ejecución pendiente. Repite el caso si necesitaste ayuda.

- **24 h:** Umbral de al menos 3 para cantidades 2,3,6: traza la decisión.
- **7 días:** Colección de tres cantidades 1,4,5, umbral 4: suma y explica por qué inicializar a cero.
- **30 días:** Para pedidos 1,2,3,4,7 admite entre 2 y 4 inclusive; entrega cuenta y suma. Contrasta una solución que solo controla mínimo.

La [rectificación](../practicas/09-rectifica-tu-solucion.md) incluye claves de recuperación; no la abras hasta intentar. Estás en el módulo siguiente a 05–08; su [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-3) se intenta después de completar el [capítulo 12](12-excepciones-registros-de-error-y-paquetes.md), no antes.

**Validación documental:** fuentes oficiales cotejadas; ejecución real en el motor pendiente. El [registro de diseño](../practicas/09-rectifica-tu-solucion.md#contraprueba-de-diseño) distingue las trazas y la contraprueba del autor de una ejecución técnica. Aprendizaje con personas no medido.

[Control PL/SQL](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/plsql-control-statements.html) · [Colecciones](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/plsql-collections-and-records.html)

[← Capítulo 08](08-bloques-plsql-y-variables.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 10 · Procedimientos y funciones](10-procedimientos-y-funciones.md)
