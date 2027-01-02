"""Contrastes de tarjetas; no ejecuta Ruby, Rails, red ni servidor."""
def plazas(capacidad, ocupadas, fija=False):
    libres = capacidad - ocupadas
    return libres, 5 if fija else libres

def respuesta(path, texto, ruta="/aviso"):
    return (200, texto) if path == ruta else (404, None)

assert plazas(5, 2) == (3, 3)
assert plazas(5, 5) == (0, 0)
assert plazas(6, 1, True) == (5, 5)
assert plazas(6, 6, True) == (0, 5)
assert plazas(6, 6) == (0, 0)
assert plazas(8, 3) == (5, 5)
assert plazas(8, 8) == (0, 0)
assert respuesta("/aviso", "Sala disponible") == (200, "Sala disponible")
assert respuesta("/aviso", "Sala cerrada") == (200, "Sala cerrada")
assert respuesta("/aviso-inexistente-prueba", "Sala cerrada") == (404, None)
assert respuesta("/aviso", "Sala disponible") == (200, "Sala disponible")
assert respuesta("/turno", "Turno 4", "/turno") == (200, "Turno 4")
assert respuesta("/turno", "Turno 7", "/turno") == (200, "Turno 7")
assert respuesta("/aviso", "Turno 7", "/turno") == (404, None)
assert respuesta("/panel", "Mesa 5", "/panel") == (200, "Mesa 5")
assert respuesta("/aviso", "Mesa 5", "/panel") == (404, None)
print("16/16 contrastes conceptuales; no ejecución Ruby/Rails")
