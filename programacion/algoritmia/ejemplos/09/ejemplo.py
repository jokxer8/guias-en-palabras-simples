def visitas_binarias(datos, objetivo):
    inicio, fin, visitas = 0, len(datos) - 1, 0
    while inicio <= fin:
        medio = (inicio + fin) // 2
        visitas += 1
        if datos[medio] == objetivo:
            break
        if datos[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return visitas

for n in (8, 16):
    datos = list(range(n))
    lineales = sum(1 for _ in datos)  # Escenario: objetivo ausente
    parejas = sum(1 for i in range(n) for j in range(i + 1, n))
    print(n, lineales, visitas_binarias(datos, n), parejas)
