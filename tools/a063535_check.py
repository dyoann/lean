import numpy as np
N=10**9//2
s=np.ones(N+1,dtype=bool); s[:2]=False
for i in range(2,int(N**.5)+1):
    if s[i]: s[i*i::i]=False
p=np.nonzero(s)[0].astype(np.int64)
a,b,c=p[:-2],p[1:-1],p[2:]
bad=np.nonzero((a+c-2*b>0)&~(b*b<a*c))[0]
print(len(p), bad[:10], [(a[i],b[i],c[i]) for i in bad[:5]])
g1=b-a; g2=c-b
m=(g2>g1)
r=(g1*g2)[m]/(b[m]*(g2-g1)[m])
print('max ratio g1g2/(b(g2-g1))',r.max())
