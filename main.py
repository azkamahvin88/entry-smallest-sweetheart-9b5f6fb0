import json as j,os,re
w=re.findall
f=os.listdir('/input')[0]
c=j.load(open('/input/'+f,'rb'))
a=w(r'\w+',c['message'])
r=[x for l in c['history']if l[0]=='u'for b in[w(r'\w+',l[6:])]if{x.lower()for x in a if x[2:]}&{x.lower()for x in b if x[2:]}for x in b if x!=x.lower()]
s='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
open('/output/'+f[:-2]+'out','w').write(j.dumps({'reply':f"{c['name']},{s[s.index(c['mood'])+1]} yes {' '.join(r)}",'remember':[x for x in a if x!=x.lower()]}))