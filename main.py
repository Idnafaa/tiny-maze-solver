from glob import*
f,=glob('/input/*');a=open(f).read().split();o='';i=1
while a[i:]:
 W=len(a[i+2])+1;g='#'.join(a[i+2:(i:=i+int(a[i])+2)])+'#'*W;v={g.index('S')};s=v;e=g.index('E');d=0
 while v and e not in v:d+=1;v={q for p in v for q in(p-W,p+W,p-1,p+1)if g[q]!='#'}-s;s|=v
 o+=f"{d if v else-1}\n"
open(f.replace('in','out'),'w').write(o)