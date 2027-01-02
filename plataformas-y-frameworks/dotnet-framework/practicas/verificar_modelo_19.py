"""Contraprueba independiente en Python, no Framework, HTTP ni carga real."""
from hashlib import sha256
def clasificar(code, body):
    if code is None: return "transporte"
    if not 200<=code<=299: return "fuera"
    return "aviso" if body else "sin aviso"
cases=[(199,"Temporal","fuera"),(200,"Listo","aviso"),(204,"","sin aviso"),
       (299,"Cambio","aviso"),(300,"Otro","fuera"),(None,"","transporte")]
for code,body,expected in cases: assert clasificar(code,body)==expected
assert bool(cases[0][1]) and clasificar(*cases[0][:2])=="fuera"
assert clasificar(200,"Listo")=="aviso"
reference=b"AB"
for value,result in [(b"AB\n",False),(b"AB",True),(b"BA",False)]:
    assert (sha256(value).digest()==sha256(reference).digest())==result
assert len(b"BA")==len(reference)
assert sha256(b"AB\n").digest()!=sha256(reference).digest()
def candidate(platform,bits,known):
    return platform=="Framework 4.8" and bits==64 and known
for p,b,k,e in [("Framework 4.8",64,True,True),("Framework 4.8",32,True,False),(".NET 8",64,True,False),("Framework 4.8",64,False,False)]:
    assert candidate(p,b,k)==e
base=[(200,"A"),(204,""),(500,"E"),(299,"B"),(None,"")]
def summarize(x): return [clasificar(*v) for v in x]
assert summarize(base)==["aviso","sin aviso","fuera","aviso","transporte"]
assert summarize(base[:3]+[(300,"B")]+base[4:])==["aviso","sin aviso","fuera","fuera","transporte"]
assert summarize([(204,"")]*5)==["sin aviso"]*5
print("20 aserciones de diseño correctas; Framework no ejecutado")
