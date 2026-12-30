"""Contrastes de diseño; no ejecuta VB.NET ni WinForms."""
checks=0
def check(a,b):
 global checks
 assert a==b,(a,b)
 checks+=1
def validate(text,lo,hi):
 try: n=int(text)
 except ValueError: return 'entero'
 return 'fuera' if n<lo or n>hi else f'ok:{n}'
for x,y in [('1','ok:1'),('3','ok:3'),('5','ok:5'),('6','fuera'),('0','fuera'),('dos','entero'),('','entero')]:check(validate(x,1,5),y)
for x,y in [('1','fuera'),('2','ok:2'),('5','ok:5'),('8','ok:8'),('9','fuera'),('x','entero')]:check(validate(x,2,8),y)
check([validate(x,1,5) for x in ['4','','0']],['ok:4','entero','fuera'])
check(5 not in (2,8),True) # rejects equality-only mutant
def task(total,fail=None):
 enabled=False; progress=[f'0/{total}']
 try:
  for i in range(1,total+1):
   if fail==i: raise ValueError
   progress.append(f'{i}/{total}')
  progress.append('Terminado')
 except ValueError: progress.append('Falló')
 finally: enabled=True
 return progress,enabled
check(task(3),(['0/3','1/3','2/3','3/3','Terminado'],True))
check(task(4,3),(['0/4','1/4','2/4','Falló'],True))
check(task(2),(['0/2','1/2','2/2','Terminado'],True))
check(task(5,1),(['0/5','Falló'],True))
check(task(4,4),(['0/4','1/4','2/4','3/4','Falló'],True))
print(checks, "contrastes de diseño; no VB.NET")
