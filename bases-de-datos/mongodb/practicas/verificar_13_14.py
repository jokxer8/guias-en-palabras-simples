"""Contrastes de diseño: NO MongoDB, autenticación ni TLS reales."""
def decision(tls, identidad, rol, recurso, objetivo, accion):
    if not tls: return 'TLS'
    if not identidad: return 'identidad'
    if recurso != objetivo or accion not in {'read': {'consulta'}, 'readWrite': {'consulta','escritura'}}.get(rol,set()):
        return 'permiso'
    return 'permitida'
casos = [
((True, True, 'read', 'A', 'A', 'consulta'),'permitida'),
((True, True, 'read','A','A','escritura'),'permiso'),
((True, True, 'readWrite','A','A','escritura'),'permitida'),
((True, True, 'readWrite','A','B','consulta'),'permiso'),
((False, True, 'readWrite','A','A','escritura'),'TLS'),
((True, False, 'readWrite','A','A','escritura'),'identidad'),
((True, True, 'readWrite','A','A','consulta'),'permitida')]
def datos(filas): return {ident:(type(v).__name__,v) for ident,v in filas}
origen=[(51,3),(52,7)]
copias=[([(51,3),(52,7)],True), ([(51,3),(53,7)],False), ([(51,3),(52,'7')],False), ([(52,7),(51,3)],True), ([(51,3),(52,8)],False)]
def comprobar(cmp, expected): assert cmp == expected
for args,esperado in casos: comprobar(decision(*args),esperado)
for filas,esperado in copias: comprobar(datos(origen)==datos(filas),esperado)
# Mutantes deliberados: solo identidad válida; solo cantidad; luego se restaura la regla.
assert (lambda args: 'permitida' if args[1] else 'identidad')(casos[1][0]) != casos[1][1]
assert len(origen)==len(copias[1][0]) and copias[1][1] is False
assert decision(*casos[1][0])==casos[1][1]
assert (datos(origen)==datos(copias[1][0]))==copias[1][1]
print('16 contrastes de diseño; sin ejecución de MongoDB')
