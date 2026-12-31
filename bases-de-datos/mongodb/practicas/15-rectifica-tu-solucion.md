# 15 · Rectifica tu solución

[Regresa al enunciado](../capitulos/15-practica-facil-consulta-un-catalogo.md)

Expectativas razonadas; no son salidas de un motor.

## Fácil

db.plantas.find({stock:{$gte:3}},{_id:1,nombre:1}); IDs 8 y 9, no se promete orden. Si empleas igualdad pierdes 9; si usas > pierdes 8. Corrige y compara conjunto, no cantidad. Reintento: umbral 2, IDs 8,9,10; con 7 ninguno.

## Intermedia

db.prestamos.updateOne({_id:22},{$set:{estado:'devuelto'}}). Quedan 20/pendiente/0,21/prestado/3,22/devuelto/3. ID 99: matchedCount 0, sin alta. Filtrar por estado podría tocar 20; comprueba IDs y cantidad antes/después. Reintento: cambiar 20 a revisado, su cantidad sigue 0.

## Difícil

db.cursos.updateOne({_id:32},{$set:{aula:'C'}}); db.cursos.find({aula:'A'},{_id:1}); queda 31 en A,32 C,33 B. Si borras y recreas puedes perder referencias o campos; no lo necesitas. Reintento: cambia 33 a A; consulta A devuelve 31 y 33.

## Recuperación después del intervalo

- 24 h: IDs 2 y 3.
- 7 días: 5 activo,6 archivado.
- 30 días: No coincidencia; no activar upsert.

## Contraprueba de diseño

[Comprobaciones de datos y decisiones 15–16](verificar_15_16.py). Modelo documental con datos ficticios; no ejecuta el motor ni acredita recuperación real.
