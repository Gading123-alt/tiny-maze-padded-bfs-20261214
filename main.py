from glob import*
a=open(f:=glob('/input/*')[0]).read().split();i=1;r=''
while a[i:]:
 R,C=map(int,a[i:i+2]);g='#'*C+'#'.join(a[i+2:(i:=i+R+2)])+'#'*C+'#'
 d={g.index('S'):0};q=[*d]
 for p in q:
  for x in p-1,p+1,p-C-1,p+C+1:
   if g[x]!='#'and x not in d:d[x]=d[p]+1;q+=x,
 r+=f'{d.get(g.index('E'),-1)}\n'
open('/output/'+f[7:-2]+'out','w').write(r)