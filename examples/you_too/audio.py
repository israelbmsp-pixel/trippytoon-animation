import sys; sys.path[:0]=["../../scripts","."]
from soundkit import *
tune([(0,T[1][1]+.05),(T[3][0],T[5][1]),(T[6][0]+.35,T[9][0]+1.5)])   # silent on the awkward beat
heaven(T[9][0]+1.45,T[11][1]+.1)
W=wa
add(X,.12,whoosh(.5),.5); add(X,1.15,clink(),.6); add(X,1.15,thud(),.25); add(X,T[1][0],pop(),.5)
h=T[2][0]; add(X,W(2,'have'),thud(),.9); add(X,W(2,'have'),sweep(900,180,.3,5),.35)
for j in range(3): add(X,T[2][1]+.12+j*.42,cricket(),.13)
for t in(W(3,'laugh')-.1,W(3,'sorry')-.25,W(4,'option')): add(X,t,pop(),.7)
add(X,W(4,'commit'),whoosh(.25),.5); add(X,W(4,'commit')+.08,ding(),.6); add(X,W(4,'commit'),thud(),.5)
add(X,T[5][0]+.3,whoosh(.25),.55); add(X,T[5][0]+.5,sweep(300,700,.16,8),.4)
add(X,T[5][1]-.05,scrape(.4),.45); add(X,T[6][0]+.3,thud(),1); add(X,T[6][0]+.32,sweep(180,320,.25,7),.4)
for j in range(4): add(X,T[7][0]+.05+j*.32,crunch(),.55)
add(X,T[8][0]+.2,pop(),.5); add(X,T[8][0]+.95,sweep(700,170,.45,4),.4)
for j,f in enumerate((233,220,207,185)): add(X,T[8][0]+.35+j*.34+(.1 if j==3 else 0),honk(f),.2)
for j in range(3): add(X,T[8][0]+.5+j*.45,thud(),.18)
for j in range(4): add(X,T[9][0]+.15+j*.4,thud(),.22)
f=T[11][1]; add(X,f-.05,sweep(900,150,.35,4),.45); add(X,f+.05,scrape(.4),.6); add(X,f+.42,thud(),1.1)
sad_trombone(f+.95)
finish()
