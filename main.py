import json as j,os,re
w=re.compile(r'[^\W_]+').findall
f=os.listdir('/input')[0]
c=j.load(open('/input/'+f,encoding='u8'))
s='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
m=s[s.index(c['mood'])+1]
g=c['message']
v={x.lower()for x in w(g)if x[2:]}
U=[];L=''
for h in c['history']:
 if h[0]=='u':U.append(h[6:])
 else:L=h[11:]
r=[]
for l in U:
 if any(x[2:]and x.lower()in v for x in w(l)):r+=[x for x in w(l)if x[0].isupper()and x!='I'and x not in r]
n=c['name']
t=' '+' '.join(r)if r else''
p=n+', '+m+t
S=lambda a:' '.join(map(str.lower,w(a)))
if L and S(p)==S(L):p=n+', '+m+' yes'+t
e=[]
for x in w(g):
 if x[0].isupper()and x!='I':
  if e and len(e[-1])+len(x)<100:e[-1]+=','+x
  else:e.append(x)
os.makedirs('/output',511,1)
open('/output/'+f[:-3]+'.out','w',encoding='u8').write(j.dumps({'reply':p,'remember':e}))
