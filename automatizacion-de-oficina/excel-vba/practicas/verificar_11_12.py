"""Comprueba modelos y archivos físicos de ensayo; no ejecuta Excel VBA."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter, defaultdict
count=0
def check(actual,expected):
    global count
    assert actual==expected,(actual,expected)
    count+=1
def sums(rows):
    result=defaultdict(int)
    for k,v in rows:result[k]+=v
    return dict(result)
rows=[("A",3),("A",8),("B",1),("B",2)]
check(sums(rows),{"A":11,"B":3})
check(dict(Counter(k for k,_ in rows)),{"A":2,"B":2})
check(sums(rows+[("A",4)]),{"A":15,"B":3})
check(sums(rows),{"A":11,"B":3})
check(sum(sums(rows+[("A",4)]).values()),18)
rows=[("Este",0),("Oeste",5),("Este",4),("Oeste",5)]
check(sums(rows),{"Este":4,"Oeste":10})
check(sums(rows[:-1]+[("Oeste",7)]),{"Este":4,"Oeste":12})
with TemporaryDirectory() as temp:
    p=Path(temp);(p/"cero.txt").write_bytes(b"");(p/"datos.txt").write_bytes(b"XYZQ")
    def model(name):
        f=p/name
        return f.stat().st_size if f.is_file() else None
    check(model("cero.txt"),0)
    check(model("falta.txt"),None)
    check(model("datos.txt"),4)
    check(model("falta.txt") or 0,0) # mutante confunde ausencia con cero
    check(model("falta.txt") is None and model("cero.txt")==0,True)
    check((p/"datos.txt").read_bytes(),b"XYZQ") # preservación
print(count,"controles de modelo/archivos físicos; no Excel VBA")
