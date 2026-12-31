from base import *
L={}
for l in open('listas.txt'):
    l=l.strip()
    if l[0]=='#':t=l[1:];L[t]=[];continue
    n,a,b=l.split('|');L[t].append((n,int(a),int(b)))
CP=[int(y) for y in G]
POS={x for l in '''Brazil 1990 Paulo Roberto Falcão;Brazil 1994 Zagallo;Brazil 1998 Vanderlei Luxemburgo;Brazil 2006 Dunga;Brazil 2010 Mano Menezes;Brazil 2014 Dunga;Italy 1962 Edmondo Fabbri;Italy 1966 Helenio Herrera;Italy 1966 Ferruccio Valcareggi;Italy 1974 Fulvio Bernardini;Italy 1986 Azeglio Vicini;Italy 1998 Dino Zoff;Italy 2006 Roberto Donadoni;Italy 2010 Cesare Prandelli;Spain 1962 José Villalonga;Spain 1966 Domènec Balmanya;Spain 1982 Miguel Muñoz;Spain 1998 José Antonio Camacho;Spain 2002 Iñaki Sáez;Spain 2018 Luis Enrique;Spain 2022 Luis de la Fuente;Netherlands 1974 George Knobel;Netherlands 1998 Frank Rijkaard;Netherlands 2014 Guus Hiddink;Belgium 2002 Aimé Anthuenis;Chile 1962 Luis Álamos;Chile 1974 Pedro Morales;Hungary 1934 Károly Dietz;Hungary 1966 Rudolf Illovszky;Hungary 1978 Ferenc Kovács'''.split(';') for x in [tuple(l.split(' ',2))]}
POS|={x for l in '''Argentina 1974 César Luis Menotti;Argentina 1990 Alfio Basile;Argentina 1994 Daniel Passarella;Argentina 1998 Marcelo Bielsa;Argentina 2006 Alfio Basile;Argentina 2010 Sergio Batista;Argentina 2014 Gerardo Martino;Argentina 2018 Lionel Scaloni;Mexico 1970 Javier de la Torre;Mexico 2002 Ricardo La Volpe;Mexico 2006 Hugo Sánchez;Uruguay 1962 Juan Carlos Corazzo_;Germany 1998 Erich Ribbeck;Germany 2006 Joachim Löw;England 2006 Steve McClaren;France 1954 Jules Bigot;France 1998 Roger Lemerre;France 2002 Jacques Santini;Sweden 1938 Gustaf Carlson;England 1982 Bobby Robson;Germany 1990 Berti Vogts;Germany 1978 Jupp Derwall;England 1990 Graham Taylor;Uruguay 1974 José X;Croatia 2006 Slaven Bilić;Canada 1986 X;Trinidad and Tobago 2002 X;Czech Republic 2006 X;Soviet Union 1958 X;Russia 1998 X;Czechoslovakia 1938 X;Czechoslovakia 1982 František Havránek;Bulgaria 1966 X;Saudi Arabia 1994 X;Iran 2006 Amir Ghalenoei;Tunisia 2002 Roger Lemerre;Saudi Arabia 2002 Gerard van der Lem;Australia 2006 Graham Arnold;Costa Rica 2014 Paulo Wanchope;Costa Rica 2018 Gustavo Matosas;Nigeria 2010 Samson Siasia;Ecuador 2018 X;Ghana 2006 Claude Le Roy;Peru 2022 X;South Africa 1998 Trott Moloto;South Africa 2010 Pitso Mosimane;Ivory Coast 2010 François Zahoui;Serbia 2006 X;Algeria 2010 Abdelhak Benchikha;Senegal 2002 X;Greece 2010 Fernando Santos;Nigeria 2018 X;Algeria 2014 X;Switzerland 1954 Jacques Spagnoli_;Switzerland 2014 Vladimir Petković;United States 1998 Bruce Arena;United States 2018 Gregg Berhalter;South Korea 1986 Park Jong-hwan;South Korea 1998 Huh Jung-moo;South Korea 1994 Anatoliy Byshovets;South Korea 2006 Pim Verbeek;South Korea 2010 Cho Kwang-rae;South Korea 2014 Uli Stielike;South Korea 2018 Paulo Bento;Yugoslavia 1986 Ivica Osim;Yugoslavia 1982 Todor Veselinović;Poland 1978 Ryszard Kulesza;Poland 2002 Zbigniew Boniek;Poland 2018 Jerzy Brzęczek;Scotland 1978 Jock Stein;Scotland 1986 Andy Roxburgh;Portugal 1966 José X;Portugal 2002 Agostinho Oliveira;Portugal 2010 Paulo Bento;Portugal 2014 Fernando Santos;Austria 1958 Karl X;Austria 1978 Karl Stotz;Austria 1990 Alfred Riedl;Cameroon 1990 Philippe Redon;Cameroon 1998 Pierre Lechantre;Cameroon 2010 Javier Clemente;Romania 1934 Peter Farmer;Romania 1990 Mircea Rădulescu;Japan 1998 Philippe Troussier;Japan 2002 Zico;Japan 2006 Ivica Osim;Japan 2010 Alberto Zaccheroni;Japan 2014 Javier Aguirre;Japan 2018 Hajime Moriyasu;Denmark 2020 X;Colombia 1990 Luis Augusto García;Colombia 1962 X;Colombia 2010 X;Paraguay 2002 Aníbal Ruiz;Cameroon 2018 Clarence Seedorf;Austria 1954 X'''.split(';') for x in [tuple(__import__('re').match(r'(.+?) (\d{4}) (.+)',l).groups())]}
MORTE={'Sepp Herberger':1977,'José Villalonga':1973,'Walter Nausch':1957,'Don Revie':1989,'Willie Ormond':1984,'Valeriy Lobanovskyi':2002,'Valeri Lobanovsky':2002,'Jean-Louis Gasset':2025,'Boris Arkadyev':1986,'Hussein Hegazi':1958,'Shuaibu Amodu':2015,'Stephen Keshi':2016,'Bruno Metsu':2013,'Tomislav Ivić':2011,'Henri Michel':2018,'Radomir Antić':2020,'Francesco Scoglio':2005,'Alketas Panagoulias':2012,'Jock Stein':1985,'Hugo Meisl':1937,'Ernst Happel':1992,'Robert Millar':1967,'Richard Møller Nielsen':2014,'Pim Verbeek':2019,'Zlatko Kranjčar':2021,'Miroslav Blažević':2023,'Ivica Osim':2022,'Aníbal Ruiz':2017,'Jimmy Hogan':1974,'Otto Glória':1986,'Otto Nerz':1949,'Diego Maradona':2020,'Vladislao Cap':1982,'Alejandro Sabella':2020,'Gaston Barreau':1958,'Sven-Göran Eriksson':2024,'Pedro Cea':1970,'Cláudio Coutinho':1981,'Luis Aragonés':2014,'Fulvio Bernardini':1984,'Hector Goetinck':1943,'João Saldanha':1990,'Osvaldo Brandão':1989,'Johan Cruyff':2016}
L['West Germany']=L['Germany']
POS|={('West Germany',b,c) for a,b,c in list(POS) if a=='Germany'}
GR={}
for l in open('grandes.txt'):
    t,y,n,z=l.strip().split('|');GR.setdefault((t,y),[]).append((n,z))
F={}
for l in open('feitos.txt'):
    n,a,x=l.strip().split('|');F.setdefault(n,[]).append((int(a),x))
def texto(n,y,t=None):
    for a,z in GR.get((t,str(y)),[]):
        if a==n:return z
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
            if n not in seen and len(out)<3 and texto(n,y) and MORTE.get(n,9999)>y:out.append((n,'a'));seen.add(n)
    for n,z in GR.get((t,str(y)),[]):
        if len(out)<3 and n not in seen:out.append((n,'m'));seen.add(n)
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
