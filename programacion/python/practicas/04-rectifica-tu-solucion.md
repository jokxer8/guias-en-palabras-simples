# Rectifica tu solución · Python 04

[← Volver a la práctica](../capitulos/04-toma-decisiones-con-if.md) · [Pistas](./04-pistas.md)

Consulta la propuesta después de resolver. Puedes usar otros nombres y estructuras si respetan los requisitos. Ejecuta y compara cada caso con tu predicción. Una solución vista no demuestra autonomía: vuelve a intentar otro caso sin ayuda.

## Fácil · Rifa

~~~python
cantidad = int(input("Cuantas boletas quieres? "))
if cantidad < 1:
    print("Debes pedir al menos una boleta.")
else:
    total = cantidad * 8
    print("Total:", total, "pesos")
~~~

−1 y 0: aviso. 1: 8 pesos. El límite es uno, no cero.


## Intermedia · Sala de actividades

~~~python
capacidad = 6
solicitud = int(input("Asientos: "))
if capacidad < solicitud:
    print("No cabe la solicitud")
else:
    print("Sobran:", capacidad - solicitud)
~~~

Para 4 sobran 2; para 6 sobran 0; para 7 hay aviso. Se supone que la solicitud es positiva, tal como indica el enunciado.


## Difícil · Cobro de taller

~~~python
cantidad = int(input("Reservas: "))
if cantidad < 1:
    print("No disponible")
else:
    print("Total:", cantidad * 9)
~~~

Con −1 y 0 no hay total; con 1 y 3 hay 9 y 27. El código inicial compara con cero, por lo que admite cero; la regla del negocio exige al menos una.

**Rectificación:** conserva resultado observado, explicación de discrepancias y corrección. Si tu respuesta no cumple un requisito, cambia una cosa y vuelve a comprobar. Validación: 10 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Para la rifa cobrar con cero revela una comparación mal situada; para la sala rechazar 6 revela un límite exclusivo incorrecto. Prueba un almacén con capacidad 3 y solicitudes 2,3,4 antes de añadir otras reglas.

## Repaso 30 días · Estacionamiento

El error es que `>=` incluye la igualdad: al escribir 4, el programa entra en la rama de rechazo. El límite máximo permite cuatro; solo debe rechazar cantidades mayores. Cambia `>=` por `>` y deja intacta la comprobación inferior.

~~~python
cantidad = int(input("Vehículos: "))
if cantidad < 1:
    print("Debe entrar al menos un vehículo")
elif cantidad > 4:
    print("No se aceptan más de cuatro vehículos")
else:
    total = cantidad * 10
    print("Total:", total, "pesos")
~~~

| Entrada | Original | Corregido |
|---:|---|---|
| 0 | Debe entrar al menos un vehículo | Debe entrar al menos un vehículo |
| 1 | Total: 10 pesos | Total: 10 pesos |
| 4 | No se aceptan más de cuatro vehículos | Total: 40 pesos |
| 5 | No se aceptan más de cuatro vehículos | No se aceptan más de cuatro vehículos |

En los rechazos no aparece ningún total. La prueba con cuatro es discriminante: los otros tres casos no revelan el defecto. Si tu solución rechaza cero o calcula fuera de los límites, revisa las condiciones y la sangría de `else`. Otras estructuras pueden resolver el problema, pero aquí la intención es practicar el cambio de un único operador.

**Reintento sin ayuda:** un taller admite de 2 a 6 bicicletas por solicitud y cobra 12 pesos por bicicleta admitida. Adapta los límites y el precio, y prueba 1, 2, 6 y 7; conserva un aviso distinto para cada rechazo. Registra si pudiste explicar ambos límites sin consultar la rectificación.

<a id="validacion-del-repaso"></a>

### Validación del repaso

En el corte del 27/12/2026 se realizaron [ocho ejecuciones desde los dos bloques publicados](verificar_repaso_04.py) con Python 3.12.16/Linux, cuatro entradas por versión. El original falla únicamente para cuatro, entre los datos indicados; el corregido satisface las cuatro entradas. No certifica otras plataformas ni aprendizaje real.
