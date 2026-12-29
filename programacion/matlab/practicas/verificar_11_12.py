from fractions import Fraction as F
from cmath import exp,pi
def tr(t,q): return sum(F(q[i]+q[i+1],2)*(t[i+1]-t[i]) for i in range(len(t)-1))
def interp(t,q,p):
 for i in range(len(t)-1):
  if t[i]<=p<=t[i+1]:
   return q[i]+F(p-t[i],t[i+1]-t[i])*(q[i+1]-q[i])
def fft(s):return [round(abs(sum(v*exp(-2j*pi*k*j/len(s)) for j,v in enumerate(s))),8) for k in range(3)]
def ode(start,rate,duration): return start+rate*duration
checks=[
(interp([0,2,5],[2,6,0],1),4),(interp([0,2,5],[2,6,0],3),4),
(tr([0,2,5],[2,6,0]),17),(tr([0,1,5],[2,6,0]),16),(tr([0,1,2],[2,6,0]),7),
(interp([0,4,5],[10,18,20],2),14),(interp([0,4,5],[10,18,20],4),18),(interp([0,4,5],[10,18,20],6),None),
(tr([0,1,4],[4,2,6]),15),(tr([0,2,4],[4,2,6]),14),(tr([0,3,4],[4,2,6]),13),
(interp([0,2,6],[1,5,5],1),3),(tr([0,2,6],[1,5,5]),26),
(interp([0,2,6],[1,3,5],1),2),(tr([0,2,6],[1,3,5]),20),
(tr([0,2,5],[0,4,2]),13),(tr([0,1,5],[3,3,1]),11),
(fft([1,0,-1,0]),[0,2,0]),(fft([1,-1,1,-1]),[0,0,4]),(fft([2,0,-2,0]),[0,4,0]),(fft([2,-2,2,-2]),[0,0,8]),
(fft([3,3,3,3]),[12,0,0]),(fft([3,0,-3,0]),[0,6,0]),(ode(3,2,2),7),(ode(3,-1,2),1),
(ode(8,3,4),20),(ode(8,-1,4),4),(ode(8,0,4),8),(ode(6,.5,4),8),(ode(6,0,4),6),
(tr([0,2,5],[4,0,6]),13),(tr([0,1,5],[4,0,6]),14),(interp([0,2,5],[4,0,6],1),2),(interp([0,1,5],[4,0,6],1),0),
(ode(4,3,2),10),(ode(4,-1,2),2),(tr([0,2,4],[3,1,5]),10),
(tr([0,3,5],[4,0,6]),12),(interp([0,3,5],[4,0,6],1),F(8,3))]
for i,(v,e) in enumerate(checks): assert v==e,(i,v,e)
assert tr([0,1,2],[4,0,6])!=13 # spacing mutant
assert fft([2,0,-2,0]).index(4)+1 != 1 # index vs Hz
assert ode(4,3,2)!=ode(4,-1,2)
print(f'{len(checks)} cálculos independientes + 3 contrastes negativos')
