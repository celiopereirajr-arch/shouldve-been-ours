import csv,json,collections,unicodedata,difflib,re,sys
import numpy as np
from scipy.optimize import linear_sum_assignment as LSA
D='/home/claude/shouldve-been-ours/dados/'
YS=[1930,1934,1938,1950,1954,1958,1962,1966,1970,1974,1978,1982,1986,1990,1994,1998,2002,2006,2010,2014,2018,2022,2026]
def nz(s):
    s=s.replace('ø','o').replace('Ø','O').replace('ł','l').replace('Ł','L').replace('đ','d').replace('Đ','D').replace('ı','i').replace('ß','ss').replace('æ','ae').replace('ð','d')
    s=unicodedata.normalize('NFKD',s);return re.sub(r'[^a-z ]',' ',''.join(c for c in s if not unicodedata.combining(c)).lower().replace("'",'')).split()
def sim(a,b):
    A,B=nz(a),nz(b)
    if not A or not B:return 0
    S=difflib.SequenceMatcher
    t=max(S(None,x,y).ratio()*(1 if min(len(x),len(y))>2 else .5) for x in A for y in B)
    return .55*t+.3*S(None,' '.join(sorted(A)),' '.join(sorted(B))).ratio()+.15*S(None,A[-1],B[-1]).ratio()+.1*(len(set(A)&set(B))>0)
CO={y:json.load(open(D+f'copas/{y}.json')) for y in YS}
SQ={(y,s['nome']):[(i,n,v) for i,n,v in s['convocados']] for y in YS for s in CO[y]['selecoes']}
NJ={}
import glob
for f in glob.glob(D+'jogadores/*.json'):
    for p in json.load(open(f))['jogadores']:NJ[p['id']]=p
