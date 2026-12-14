import os,glob
g=os.getenv
f=glob.glob(g("MAKEFUN_INPUT_DIR","/input")+"/*.in")[0]
t=open(f).read().split();o=[];i=1
for _ in[0]*int(t[0]):
 r,c=map(int,t[i:i+2]);i+=2
 a="#".join(t[i:i+r]);i+=r;c+=1
 q=v={a.find("S")};e=a.find("E");d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-c,x+c)if 0<=y<len(a)and a[y]>"#"and y not in v}
  v|=q;d+=1
 o+=str(d if e in q else-1),
open(g("MAKEFUN_OUTPUT_DIR","/output")+"/"+f.split("/")[-1][:-3]+".out","w").write("\n".join(o)+"\n")