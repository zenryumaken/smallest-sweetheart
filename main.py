import json,os,re
W=re.compile(r'\w+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()]
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f))
n,d,h,g=c.values()
w={x.lower()for x in W(g)if x[2:]}
r=[z for x in h if x[0]=='u'and{y.lower()for y in W(x[6:])}&w for z in N(x[6:])]
M='angry rant anxious safe bored quest excited hype happy yay lonely alone sad hug tired rest'.split()
m=M[M.index(d)+1]
p=[x[11:]for x in h if x[0]=='c']
a=n+' '+m+'!'+' '.join(r)
a=('oh '+a,a)[[z.lower()for z in W(a)]!=(p and[x.lower()for x in W(p[-1])])]
json.dump(dict(reply=a,remember=N(g)),open('/output/'+f[:-2]+'out','w'))