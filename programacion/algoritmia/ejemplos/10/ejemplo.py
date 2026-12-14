from bisect import bisect_left

original = [8, 1, 6, 3, 7, 4]
ordenada = sorted(original)

for consulta in (2, 9, 8, 6):
    posicion = bisect_left(ordenada, consulta)
    binaria = posicion < len(ordenada) and ordenada[posicion] == consulta
    print(consulta, consulta in original, binaria)
