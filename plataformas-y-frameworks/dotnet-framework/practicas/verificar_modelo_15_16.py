"""Contrastes Python de datos del capítulo y módulo, no ejecución C#/.NET."""
import hashlib
a=hashlib.sha256(b'a').hexdigest()
assert a=='ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb'
assert a!=hashlib.sha256(b'a\n').hexdigest()
ref=hashlib.sha256(b'abc').hexdigest()
assert ref.startswith('ba7816bf')
for val,ok in [(b'abc',True),(b'abc\n',False),(b'abd',False),(b'abC',False)]:
    assert (hashlib.sha256(val).hexdigest()==ref)==ok
assert len(b'abc')==len(b'abd') and hashlib.sha256(b'abd').hexdigest()!=ref
fichas=[('4.8','x64',True),('8','x64',True),('4.8','x86',True),('4.8','x64',False)]
def candidata(f): return f==('4.8','x64',True)
assert [candidata(f) for f in fichas]==[True,False,False,False]
assert [f[1]=='x64' for f in fichas]!=[True,False,False,False]
assert not candidata(('4.8','x86',True))
opciones={'TEXTO','RESUMEN'}
assert [x in opciones for x in ['TEXTO','RESUMEN','ARCHIVO','','texto','RESUMEN ']]==[True,True,False,False,False,False]
assert 'texto'.upper() in opciones  # defecto: normalizar rompe regla exacta
assert 'texto' not in opciones
def aviso(c,t): return c is not None and 200<=c<300 and bool(t)
datos=[(200,'aviso'),(299,''),(300,'texto'),(None,''),(204,''),(299,'texto')]
assert [aviso(*p) for p in datos]==[True,False,False,False,False,True]
assert (300>=200 and bool('texto')) and not aviso(300,'texto')
assert 200<=299<300 and not aviso(299,'')
assert sum(x=='ok' for x in ['ok','fallo','pendiente'])==1
print('15 sentencias assert (18 ejecuciones) Python: huellas de bytes, fichas, opciones, HTTP y progreso; sin C# ni APIs Windows.')
