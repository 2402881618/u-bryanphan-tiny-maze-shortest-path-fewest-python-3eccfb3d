import os
n, = os.listdir(i:= os.getenv("MAKEFUN_INPUT_DIR","/input"))
o = open(os.getenv("MAKEFUN_OUTPUT_DIR","/output")+"/"+n[:-2]+"out","w")
l = open(i+"/"+n).read().split();x = 1
while l[x:]:
  r,c = map(int,l[x:x+2]);x+=2;g = "#"*c+"#".join(l[x:x+r])+"#"*c+"#";x+=r;s,t = map(g.find,"SE");f = v = {s};d = 0
  while t not in f and f:
    f = {q for p in f for q in(p+~c,p-~c,p-1,p+1)if q not in v and g[q]!="#"};v|=f;d+=1
  print(d if t in f else-1,file = o)