import json,re,glob
O,TR=json.load(open('/home/claude/copa/cx/pos2.json'));R='/home/claude/shouldve-been-ours/';n=0
for f in glob.glob(R+'dados/jogadores/*.json'):
    L=open(f).read().split('\n');k=0
    for x,l in enumerate(L):
        m=re.match(r'\{"id":(\d+),',l)
        if not m or m[1] not in O and m[1] not in TR:continue
        i=m[1]
        if i in TR:l,c=re.subn(r'"posicao":"\w+"','"posicao":"%s"'%TR[i],l);assert c==1
        if i in O:l,c=re.subn(r'("posicao":"\w+")',lambda q:q[1]+',"tambem":'+json.dumps(O[i],separators=(',',':')),l);assert c==1,l
        L[x]=l;k+=1
    if k:open(f,'w').write('\n'.join(L));n+=k
print(n,len(O))
