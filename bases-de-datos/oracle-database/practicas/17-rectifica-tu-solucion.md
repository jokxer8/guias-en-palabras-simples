# 17 · Rectifica tu solución

[Regresa al enunciado](../capitulos/17-practica-facil-catalogo-y-consultas.md)

Estas respuestas son expectativas de diseño, no resultados del motor.

## Fácil

WHERE cantidad >= 5 ORDER BY cantidad DESC,id ASC. IDs 8,3,5. Con >5 queda 8; sin orden por ID el empate no está garantizado. Reintento: si 9 cambia a 6, orden 8,9,3,5.

## Intermedia

Este:3/2/8; Oeste:2/2/8. COUNT(*) cuenta registros; COUNT(cantidad) confirma presencia. Un DISTINCT de cantidades eliminaría un 4 legítimo. Reintento: añade Oeste/NULL, Oeste=3/2/8.

## Difícil

SELECT c.id, COUNT(p.producto), SUM(p.cantidad) FROM catalogo c LEFT JOIN pedidos p ON c.id=p.producto GROUP BY c.id ORDER BY c.id; 1=2/5, 2=1/0, 3=0/NULL. Una unión interna pierde 3; COUNT(*) cuenta fila extendida para 3. Reintento: añade pedido 3/2; 3=1/2.

## Recuperación después del intervalo

- 6,1,4.
- 4 filas,3 valores,6 de suma.
- A=1 pedido, suma 0; B=0 pedidos, suma NULL.

## Contraprueba de diseño

[Verificador de datos y decisiones](verificar_17_18.py), modelo independiente; no ejecuta el motor ni prueba permisos reales.
