from base import *
L={}
for l in open('listas.txt'):
    l=l.strip()
    if l[0]=='#':t=l[1:];L[t]=[];continue
    n,a,b=l.split('|');L[t].append((n,int(a),int(b)))
CP=[int(y) for y in G]
POS={x for l in '''Brazil 1990 Paulo Roberto Falcão;Brazil 1994 Zagallo;Brazil 1998 Vanderlei Luxemburgo;Brazil 2006 Dunga;Brazil 2010 Mano Menezes;Brazil 2014 Dunga;Italy 1962 Edmondo Fabbri;Italy 1966 Helenio Herrera;Italy 1966 Ferruccio Valcareggi;Italy 1974 Fulvio Bernardini;Italy 1986 Azeglio Vicini;Italy 1998 Dino Zoff;Italy 2006 Roberto Donadoni;Italy 2010 Cesare Prandelli;Spain 1962 José Villalonga;Spain 1966 Domènec Balmanya;Spain 1982 Miguel Muñoz;Spain 1998 José Antonio Camacho;Spain 2002 Iñaki Sáez;Spain 2018 Luis Enrique;Spain 2022 Luis de la Fuente;Netherlands 1974 George Knobel;Netherlands 1998 Frank Rijkaard;Netherlands 2014 Guus Hiddink;Belgium 2002 Aimé Anthuenis;Chile 1962 Luis Álamos;Chile 1974 Pedro Morales;Hungary 1934 Károly Dietz;Hungary 1966 Rudolf Illovszky;Hungary 1978 Ferenc Kovács'''.split(';') for x in [tuple(l.split(' ',2))]}
MORTE={'Cláudio Coutinho':1981,'Luis Aragonés':2014,'Fulvio Bernardini':1984,'Hector Goetinck':1943,'João Saldanha':1990,'Osvaldo Brandão':1989,'Johan Cruyff':2016}
F={}
for l in open('feitos.txt'):
    n,a,x=l.strip().split('|');F.setdefault(n,[]).append((int(a),x))
def texto(n,y):
    f=[z for z in F.get(n,[]) if z[0]<y or (z[0]==y and 0)]
    return max(f)[1] if f else None
def per(t,n,y):
    r=[]
    for m,a,b in L[t]:
        if m!=n or a>y or (t,str(y),n) in POS and a==y:continue
        b=min(b,y);r.append(str(a) if a==b else f'{a} a {b}')
    return ', '.join(r)
def cand(t,y):
    p=max([c for c in CP if c<y] or [y-4]);out=[];seen=set()
    for n,a,b in L[t]:
        # ciclo: esteve no cargo depois da Copa anterior e até esta
        if n in seen or MORTE.get(n,9999)<=y or a==y and (t,str(y),n) in POS:continue
        if any(m==n and b2>p and a2<=y and not(a2==p) or (m==n and a2<=p and b2>p) for m,a2,b2 in L[t]):
            out.append((n,'c'));seen.add(n)
    if len(out)<3:
        for n,a,b in sorted([x for x in L[t] if x[2]<=p and x[2]>=y-14],key=lambda x:-x[2]):
            if n not in seen and len(out)<3 and MORTE.get(n,9999)>y:out.append((n,'a'));seen.add(n)
    return out

if __name__=='__main__':
    falta={};n3=0;tot=0
    for t in L:
        for y in G:
            if t in G[y] and y!='1970':
                c=cand(t,int(y));tot+=1
                for n,k in c:
                    if not texto(n,int(y)):falta.setdefault(n,[]).append((t,y,k))
                ok=[n for n,k in c if texto(n,int(y))]
                if len(ok)<3:print(t,y,len(ok),'de',len(c),ok)
    print(tot,falta)
