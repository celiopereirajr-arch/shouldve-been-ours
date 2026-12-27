# campeão/vice(/3.º) por ano; ano = fim da época. Fontes: Wikipédia (Paulista, Carioca, listas nacionais, Libertadores)
A={}
def L(pais,liga,ab,ini,txt):
    d=dict(x.split('=') for x in ab.split('|'));y=ini;o=A.setdefault((pais,liga),[])
    for t in txt.split():
        if t[0]=='@':y=int(t[1:]);continue
        if t!='-':
            for r in t.split(';'):o.append((y,[d.get(c,c) for c in r.split('/')]))
        y+=1
L('Brazil','Paulista','P=Palmeiras|I=Paulistano|C=Corinthians|S=Santos|T=São Paulo|U=Portuguesa|H=Hespanha|N=SC Internacional|A=Auto|G=Germânia|Y=Ypiranga|X=XV de Piracicaba|O=Ponte Preta|L=Inter de Limeira|R=Guarani|J=São José|B=Bragantino|V=Novorizontino|F=Botafogo SP|K=Ituano|W=União São João',1926,'P/A;I/G P/S;I/H C/S;N/I C/S;I/N C/T T/P P/T P/T P/T U/Y;S/P U/Y;P/C C/P C/T C/P P/U C/T P/C T/C P/T T/C T/C P/C T/S T/P P/S C/P C/T T/P C/P S/C S/T T/S S/T P/S S/U S/P S/C P/T S/P S/P P/C S/T S/C S/P T/P T/P P/T U/P P/C T/U P/X C/O S/T C/O T/S T/O C/T C/T S/C T/U L/P T/C C/R T/J B/V T/C T/P P/C P/T C/P P/T C/T T/C C/P T/S C/F K/W')
L('Brazil','Carioca','F=Flamengo|U=Fluminense|V=Vasco da Gama|B=Botafogo|A=América|C=São Cristóvão|G=Bangu|M=Madureira|O=Olaria|N=Andarahy|I=Americano',1926,'C/V F/U A/V V/A B/V A/V B/F B/O;G/U B/N;V/C B/V;A/U V/M;U/F C/M;U/F U/F F/V U/F U/F F/B F/U F/V V/B U/B V/B B/V V/U V/A U/G V/F F/U F/A F/A V/U B/U V/F U/B A/U B/F B/F F/U U/G F/G G/F B/G B/F U/F V/U U/F F/U U/F F/V U/B U/V V/F F/V F/U U/V F/V V/F U/F U/F U/G F/V V/F V/F B/F B/V F/U V/F V/U V/F U/F F/V B/V V/F F/V F/V F/V U/I')
L('Brazil','Mineiro','A=Atlético Mineiro|C=Cruzeiro|M=América MG|V=Villa Nova|S=Siderúrgica|T=Tupi|D=Democrata SL|G=Democrata GV|K=Caldense|I=Ipatinga',1926,'A A/M C/A C/A C/M A/C V/C;A V/T V/A V/A A/S S/V A/S A/M C/A A/S A/M C/A C/A C/V A/V A/V M/A A/M A/C V/A A/S A/V A/C A/D A;C M/D A/M C/M C/S C/M A/C A/D S/M C/M C/A C/A C/A C/A A/C M/C C/A C/M C/A C/A A/C C/A A/C A/C A/C A/C A/C A/C C/A A/C A/C C/A A/C A/C C/A A/G C/M M/A C/A A/M C/A C/V C/A A/M A/C M/A K/I')
L('Brazil','Gaúcho','G=Grêmio|I=Internacional|P=Pelotas|B=Bagé|Y=Guarany de Bagé|F=Floriano|R=Renner|D=Brasil de Pelotas|J=Juventude|X=Caxias',1926,'G/Y I/B - - P/G G G/P -/G I/G -/G -/I - Y - I/B I I/F I I/B I/P G I/F I G/F I/F I/P I/F I/D R/D I/D G/P G/B G/Y G G/P I/G G/I G/I G/I G/J G/I G/I G/I I/G I/G I/G I/G I/G I/G I/G I/G G/I I/G G G/I I/G I/G I/D I/G G/I G/I G/I G/I G/I G/X I/G I/G G/I I/J G/I G/J I/G J/I G/I X/G G/J I')
L('Argentina','Argentina','B=Boca Juniors|R=River Plate|I=Independiente|S=San Lorenzo|A=Racing Club|H=Huracán|E=Estudiantes de La Plata|G=Gimnasia y Esgrima La Plata|V=Vélez Sársfield|C=Rosario Central|N=Newell\'s Old Boys|F=Ferro Carril Oeste|J=Argentinos Juniors|P=Estudiantil Porteño|L=Almagro|K=Sportivo Barracas|Q=Barracas Central|D=Dock Sud|T=Nueva Chicago|Z=Banfield|W=Lanús|X=Chacarita Juniors|Y=Quilmes|M=Talleres de Córdoba|U=Unión|O=Racing de Córdoba|2=Colón',1926,'B/J;I/S S/B H/B G/B B/E P/L;B/S K/Q;R/I D/T;S/B P/Z;B/I B/I S/H;R/S R/I I/R I/R B/I R/S R/S B/R B/R R/B S/B R/B I/R A/R A/B A/Z R/A R/V B/I R/A R/W R/S A/B S/A I/R A/S B/R I/R B/I B/R A/R E/A;I/E S/E;V/R X/R;B/R I/R;B/C I/V;C/S S/A;S/R H/B;C/R N/C;S/C R/H;R/E B/H;B/R R/I;I/M Y/B;I/R R/V;R/U R/J;C/O B/F;R/F E/I;F/Y I/S;E/I J/F;F/R J/V R/N C/N N/S I/B R/I N/B R/B N/V;B/R V/I;R/V I/H;R/S S/G;V/A V/G;R/I R/2;R/B V/W;B/G B/R;R/C R/I;B/R S/R;A/R R/G;I/B')
L('Soviet Union','URSS','C=CSKA Moscow|D=Dynamo Moscow|T=Dinamo Tbilisi|S=Spartak Moscow|K=Dynamo Kyiv|P=Torpedo Moscow|H=Shakhtar Donetsk|M=Dinamo Minsk|L=Lokomotiv Moscow|R=SKA Rostov-on-Don|N=Neftyanik Baku|A=Ararat Yerevan|Z=Zorya Voroshilovgrad|O=Chornomorets Odesa|E=Zenit Leningrad|I=Dnipro Dnipropetrovsk|V=Žalgiris Vilnius',1950,'C/D/T C/T/H S/K/D S/T/P D/S/M D/S/C S/D/C D/P/S S/D/C D/L/T P/K/D K/P/S S/D/T D/S/M T/P/C P/K/C K/R/N K/D/T K/S/P S/K/T C/D/S K/A/T Z/K/T A/K/D K/S/O K/H/D D/A/T;P/K/T K/T/P T/K/H S/H/K K/S/E K/S/T M/K/S I/S/M E/S/I K/S/I K/D/S S/I/V I/K/P S/I/K K/C/D C/S/P')
L('Hungary','Hungria','F=Ferencváros|M=MTK|U=Újpest|B=Bocskai|C=Csepel|H=Honvéd|V=Vasas|N=Nagyvárad|G=Győr|T=Tatabánya|D=Videoton|S=Salgótarján|Y=Diósgyőr|P=Pécs|Z=Szeged',1928,'F/M/U M/F/U U/F/M U/M/F F/U/M U/M/F F/U/B U/F/M M/U/F M/F/U F/U/M U/F/M F/M/U F/U/Z C/U C/N/F N/F U/F/C U/V/C U/H/V C/V/M F/M/H H/F/M M/H/U H/M/U M/H/V H/M/F H/M/F - V/M/U M/H/F C/M/H U/F/V V/U/M V/U/F F/M/U F/H/T V/F/U V/F/T F/U/G F/U/V U/H/F U/F/H U/F/V U/H/S U/F/V U/F/G U/H/F F/D/U V/U/F U/H/M U/F/Y H/U/V F/T/V G/F/T G/F/H H/G/D H/G/D H/P/G M/U/T H/T/U H/F/M U/M/F')
L('Czechoslovakia','Checoslováquia','S=Sparta Prague|L=Slavia Prague|V=Viktoria Žižkov|B=Slovan Bratislava|D=Dukla Prague|O=Baník Ostrava|I=Inter Bratislava|H=Hradec Králové|N=Slovan Nitra|T=Jednota Trenčín|P=Tatran Prešov|R=Spartak Trnava|K=Košice|Z=Zbrojovka Brno|M=Bohemians Prague|W=Vítkovice|Q=Plzeň|J=Prostějov',1926,'S/L S/L V/L L/V L/S L/S S/L L/S L/S L/S S/L L/S S/L S/L L/S L/Q L/J L/S S/L - S/L L/S S/L B/S B/S B/S S/B D/S S/O B/D D/B D/S D/S I/D H/B D/I D/N D/T D/B S/P D/S S/B R/B R/B B/R R/K R/B R/P B/D B/I O/B D/I Z/D D/O O/Z O/D D/O M/O S/D S/M W/S S/W S/D S/O S/O S/B B/S S/L')
L('Yugoslavia','Jugoslávia','G=Građanski Zagreb|J=SK Jugoslavija|H=Hajduk Split|B=OFK Belgrade|C=Concordia Zagreb|K=HAŠK Zagreb|P=Partizan|D=Dinamo Zagreb|R=Red Star Belgrade|V=Vojvodina|S=Sarajevo|Z=Željezničar|M=Velež Mostar|L=Slavija Sarajevo',1926,'G/J H/B G/H H/B C/J B/C C/H B/H - B/J B/L G/H K/B B/G G/B @1947 P/D D/H P/R H/R R/D H/R R/H D/P H/B R/P R/V D/P R/P R/D P/R P/V P/D R/B P/S V/D S/D R/P R/D R/P H/Z Z/R R/M H/M H/V P/H R/D P/R D/H R/S R/H D/R P/H R/P S/H P/R P/M R/P V/R R/D R/D R/P')
L('Austria','Áustria','A=Admira|R=Rapid Vienna|F=First Vienna|U=Austria Vienna|S=Wiener Sport-Club|W=Wacker Wien|L=LASK|I=Wacker Innsbruck|Z=Austria Salzburg|V=VÖEST Linz|T=Swarovski Tirol|G=Sturm Graz|C=FC Wien|K=Wiener AC|D=Floridsdorfer AC',1928,'A/R R/A R/A F/A A/F F/R A/R R/A A/F A/U R/S A/W R/W R/W F/C F/K F/D - R/U W/R R/W U/R U/R R/W R/U U/W R/U F/S R/W R/F S/R S/R R/S U/F U/L U/A R/U L/R A/R R/I R/I U/S U/S I/Z I/U I/R V/I I/V U/I I/R U/R U/S U/V U/G R/U R/U U/R U/R U/R R/U R/U T/A T/U U/T U/Z U/Z Z/U Z/G R/G Z/R G/R')
L('Portugal','Portugal','B=Benfica|P=Porto|S=Sporting CP|E=Belenenses|A=Atlético CP|C=CUF Barreiro|K=Académica|G=Vitória de Guimarães|V=Vitória de Setúbal|O=Boavista',1935,'P/S/B B/P/S B/E/S B/P/S P/S/B P/S/E S/P/E B/S/E B/S/E S/B/A B/E/S E/B/S S/B/P S/B/E S/B/E B/S/A S/P/B S/B/P S/B/E S/P/B B/E/S P/B/E B/P/E S/P/B P/B/E B/S/E B/S/P S/P/B B/P/S B/P/S B/P/C S/B/P B/K/P B/S/P B/P/G S/B/V B/S/P B/V/S B/E/V S/B/V B/P/S B/O/E B/S/P P/B/S P/B/S S/P/B B/P/S S/B/P B/P/S B/P/S P/S/B P/B/S B/P/G P/B/E B/P/O P/B/S B/P/S P/B/O P/B/S B/P/S P/S/B')
L('Germany','Alemanha até 1963','F=Greuther Fürth|N=1. FC Nürnberg|H=Hertha BSC|V=Hamburg|K=Holstein Kiel|M=1860 Munich|B=Bayern Munich|E=Eintracht Frankfurt|D=Fortuna Düsseldorf|S=Schalke 04|G=VfB Stuttgart|A=Hannover 96|L=1. FC Kaiserslautern|W=VfR Mannheim|O=Borussia Dortmund|Q=Kickers Offenbach|P=Preußen Münster|R=1. FC Saarbrücken|T=Rot-Weiss Essen|J=Karlsruher SC|C=1. FC Köln|X=Rapid Vienna|Z=Admira|Y=Dresdner SC',1926,'F/H N/H V/H F/H H/K H/M B/E D/S S/N S/G N/D S/N A/S S/Z @1948 N/L W/O G/Q L/P G/R L/G A/L T/L O/J O/V S/V E/Q V/C N/O C/N O/C')
L('East Germany','RDA','D=Dynamo Dresden|J=Carl Zeiss Jena|M=1. FC Magdeburg|B=BFC Dynamo|V=Vorwärts Berlin',1970,'D/J M/B D/J M/J M/J')
# Uruguai: Peñarol e Nacional ganharam todos os campeonatos de 1932 a 1975; os vices não entram
L('Uruguay','Uruguai','P=Peñarol|N=Nacional',1926,'- - P/N P/N - - P/N N/P N/P P/N P/N P/N P/N N/P N/P N/P N/P N/P P/N P/N N/P N/P N/P P/N N/P P/N N/P P/N P/N N/P N/P N/P P/N P/N P/N P/N P/N N/P P/N P/N N/P P/N P/N N/P N/P N/P N/P P/N P/N P/N')
LIB='1960 Peñarol/Olimpia;1961 Peñarol/Palmeiras;1962 Santos/Peñarol;1963 Santos/Boca Juniors;1964 Independiente/Nacional;1965 Independiente/Peñarol;1966 Peñarol/River Plate;1967 Racing Club/Nacional;1968 Estudiantes de La Plata/Palmeiras;1969 Estudiantes de La Plata/Nacional;1970 Estudiantes de La Plata/Peñarol;1971 Nacional/Estudiantes de La Plata;1972 Independiente/Universitario;1973 Independiente/Colo-Colo;1974 Independiente/São Paulo;1975 Independiente/Unión Española;1976 Cruzeiro/River Plate;1977 Boca Juniors/Cruzeiro;1978 Boca Juniors/Deportivo Cali;1979 Olimpia/Boca Juniors;1980 Nacional/Internacional;1981 Flamengo/Cobreloa;1982 Peñarol/Cobreloa;1983 Grêmio/Peñarol;1984 Independiente/Grêmio;1985 Argentinos Juniors/América de Cali;1986 River Plate/América de Cali;1987 Peñarol/América de Cali;1988 Nacional/Newell\'s Old Boys;1989 Atlético Nacional/Olimpia;1990 Olimpia/Barcelona SC;1991 Colo-Colo/Olimpia;1992 São Paulo/Newell\'s Old Boys;1993 São Paulo/Universidad Católica;1994 Vélez Sársfield/São Paulo;1995 Grêmio/Atlético Nacional;1996 River Plate/América de Cali;1997 Cruzeiro/Sporting Cristal;1998 Vasco da Gama/Barcelona SC;1999 Palmeiras/Deportivo Cali;2000 Boca Juniors/Palmeiras;2001 Boca Juniors/Cruz Azul;2002 Olimpia/São Caetano'
PRATA="""1970: Brito, Francisco Reyes, Everaldo, Dirceu Lopes, Samarone, Tostão, Paulo Cézar Caju
1971: Dirceu Lopes, Rivellino, Edu
1972: Leão, Elías Figueroa, Marinho Chagas, Piazza, Ademir da Guia, Paulo Cézar Caju
1973: Zé Maria, Atilio Ancheta, Alfredo, Marinho Chagas, Dirceu Lopes, Pedro Rocha, Mirandinha
1974: Elías Figueroa, Zico, Mário Sérgio
1975: Waldir Peres, Nelinho, Elías Figueroa, Amaral, Marco Antônio, Paulo César Carpegiani, Falcão, Zico, Gil
1976: Manga, Elías Figueroa, Toninho Cerezo, Paulo Isidoro, Paulo Cézar Caju
1977: Zé Maria, Oscar Bernardi, Polozzi, Marco Antônio, Toninho Cerezo, Zico, Reinaldo
1978: Manga, Falcão
1979: João Leite, Nelinho, Mauro Galvão, Jorge Mendonça, Falcão, Joãozinho, Roberto Dinamite
1980: Carlos, Nelinho, Luizinho, Júnior Capacete, Batista, Toninho Cerezo, Sócrates
1981: Darío Pereyra, Marinho Chagas, Paulo Isidoro, Roberto Dinamite
1982: Carlos, Leandro, Juninho Fonseca, Edinho, Batista, Zico, Careca
1983: Nelinho, Darío Pereyra, Júnior Capacete, Paulo Isidoro, Reinaldo, Éder
1984: Júnior Capacete, Romerito, Renato Gaúcho, Roberto Dinamite, Hugo de León
1985: Leandro, Mauro Galvão, Alemão, Rubén Paz, Careca
1986: Gilmar Rinaldi, Darío Pereyra, Ricardo Rocha, Careca
1987: Cláudio Taffarel, Mazinho, Zico, Renato Gaúcho
1988: Cláudio Taffarel, Mazinho, Zinho
1989: Ricardo Rocha, Mazinho, Raí, Bismarck
1990: César Sampaio, Renato Gaúcho
1991: Márcio Santos, Ricardo Rocha, Leonardo, Mauro Silva
1992: Cafu, Mauro Silva, Zinho, Renato Gaúcho, Bebeto
1993: Dida, Cafu, Ricardo Rocha, Roberto Carlos, César Sampaio, Rivaldo, Edmundo
1994: Roberto Carlos, Zinho, Rivaldo
1995: Carlos Gamarra, Giovanni, Túlio
1996: Dida, Carlos Gamarra, Zé Roberto, Djalminha
1997: Carlos Germano, Zé Carlos, Júnior Baiano, Doriva, Zinho, Edmundo
1998: Dida, Francisco Arce, Carlos Gamarra, Vampeta, Edílson
1999: Dida, Roque Júnior, Vampeta, Freddy Rincón, Juliano Belletti
2000: Rogério Ceni, Francisco Arce, Lúcio, Ricardinho, Juninho Paulista, Ronaldinho, Romário
2001: Francisco Arce, Kléberson
2002: Kaká"""
OURO={1973:['Atilio Ancheta'],1974:['Zico'],1975:['Waldir Peres'],1976:['Elías Figueroa'],1977:['Toninho Cerezo'],1978:['Falcão'],1979:['Falcão'],1980:['Toninho Cerezo'],1981:['Paulo Isidoro'],1982:['Zico'],1986:['Careca'],1987:['Renato Gaúcho'],1988:['Cláudio Taffarel'],1989:['Ricardo Rocha'],1990:['César Sampaio'],1991:['Mauro Silva'],1993:['César Sampaio'],1995:['Giovanni'],1996:['Djalminha'],1997:['Edmundo'],1998:['Edílson'],2000:['Romário'],2002:['Kaká']}
