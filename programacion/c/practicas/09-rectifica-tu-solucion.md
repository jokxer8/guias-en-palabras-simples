# 09 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/09-agrupa-datos-y-separa-archivos.md) · [Pistas](09-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

En main crea Producto ficha={"Lapiz",5}; mostrar(&ficha);. Compila ambos .c; muestra Lapiz: 5.

**Si tu intento falla:** Si compilas solo main, el prototipo no aporta el cuerpo de mostrar: enlaza ambos .c.

## Intermedia

Ambas líneas conservan nombre y cantidad; la segunda llamada no sobrescribe la primera.

**Si tu intento falla:** No reutilices un único objeto sin guardar el estado; inicializa dos fichas y llama a mostrar para cada dirección.

## Difícil

Declara char ubicacion[20]; en la estructura, inicializa tercera parte de ambas fichas y usa printf con tres campos; cantidades y zonas distintas permanecen juntas.

**Si tu intento falla:** La definición de struct debe venir del mismo .h en ambas fuentes; evita dos definiciones distintas y verifica campos en orden.

**Un intento nuevo sin consultar:** Modela «Regla», cantidad 3; muestra la ficha desde una función de otro .c. Conserva tu predicción y registra qué ocurrió.

Parte de [producto.h](../ejemplos/09/producto.h), [producto.c](../ejemplos/09/producto.c) y [main.c](../ejemplos/09/main.c). En la declaración de la estructura, junto a nombre y cantidad, añade `char ubicacion[20];`. Inicializa dos fichas en main en ese orden: `Producto a={"Lapiz",3,"Norte"}; Producto b={"Lapiz",4,"Sur"};`. En el cuerpo de mostrar de producto.c conserva la comprobación del puntero si existe y añade la ubicación al printf con un marcador %s. Llama `mostrar(&a);` y `mostrar(&b);`. Compila ambos .c con el comando del capítulo. Comprueba por campos Lapiz,3,Norte y Lapiz,4,Sur. El encabezado único garantiza que ambos .c interpretan el mismo tipo; si dejas una definición antigua en uno de ellos, el contrato no está actualizado.
