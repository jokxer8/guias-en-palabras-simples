# 12 · Rectifica tu solución

[Regresa al enunciado](../capitulos/12-replica-particion-y-disponibilidad.md)

Expectativas razonadas, no salidas del motor.

## Fácil

2/3 permite elección si candidato elegible; 1/3 no. Afirmar que un nodo basta falla al segundo caso. Reintenta con F solo y luego F,D comunicados: no/sí.

## Intermedia

X: 99,20; Y: 100,101. Consulta por 100 va a Y en el modelo, sin clave puede consultar ambos. Si 100 cae en X, revisa desigualdad; si 101 no cae en Y, probaste solo frontera. Reintenta 98,100,105.

## Difícil

Hay dos identidades y seis copias; disponibilidad por mayoría posible tras elección, volumen por repartición, borrado por recuperación de respaldo histórico comprobado. Repetir copias no evita borrado propagado. Reintenta 3 y 4 con tres copias y un miembro disponible: dos identidades, seis copias, sin elección.

## Recuperación después del intervalo

24 h: 1/3 no. 7 días: X=29; Y=30,33. 30 días: dos identidades, seis copias antes de borrar; eliminación puede replicarse. Recuperación requiere respaldo comprobado.

## Contraprueba de diseño

[Verificador de diseño compartido 11–12](verificar_11_12.py): 19 aserciones reproducibles en Python, sin motor.

Traza en papel con 2 y 1 votos, además de 99,100,101; mutante que acepta cualquier voto falla con 1, y mutante igualdad exclusiva falla con 101. No es prueba de elección, sharding o durabilidad real.

[Regresa al enunciado](../capitulos/12-replica-particion-y-disponibilidad.md)
