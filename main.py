import json as j,os,re
w=re.compile(r'\w+').findall
f=os.listdir('/input')[0]
c=j.load(open('/input/'+f,'rb'))
a=w(c['message'])
v={x.lower()for x in a if x[2:]}
r=[]
for l in[h[6:]for h in c['history']if h[0]=='u']:
 b=w(l)
 if v&{x.lower()for x in b if x[2:]}:r+=[x for x in b if x!=x.lower()]
s='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
p=f"{c['name']},{s[s.index(c['mood'])+1]} yes {' '.join(r)}"
os.makedirs('/output',511,1)
open('/output/'+f[:-2]+'out','w').write(j.dumps({'reply':p,'remember':[x for x in a if x!=x.lower()]}))
