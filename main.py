from os import environ as E,listdir
I,O=[E[f'MAKEFUN_{x}_DIR']for x in('INPUT','OUTPUT')]
f,=listdir(I);L=open(f'{I}/{f}').read().split();i=1;A=''
while L[i:]:
 r,c=map(int,L[i:i+2]);w=c+1;s='#'*w+'#'.join(L[i+2:i+r+2])+'#'*w;i+=r+2
 q=[s.index('S')];v={q[0]:0}
 for p in q:
  for x in p-1,p+1,p-w,p+w:
   if s[x]!='#'and x not in v:v[x]=v[p]+1;q+=x,
 A+=f"{v.get(s.index('E'),-1)}\n"
open(f'{O}/{f[:-2]}out','w').write(A)
