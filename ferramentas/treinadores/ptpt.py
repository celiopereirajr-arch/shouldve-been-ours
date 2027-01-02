# Textos dos técnicos em português de Portugal, a partir dos do jogo: troca as palavras e confere o que sobrou.
# Uso: python3 ferramentas/treinadores/ptpt.py
import json,re,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dados/treinadores/')
# primeiro as frases que mudam inteiras
F={
'Italiano que preparou o time para as Eliminatórias.':'Italiano que preparou a equipa para a qualificação.',
'Símbolo do Vélez, o time da garra.':'Símbolo do Vélez, a equipa da garra.',
'Levou o time pelas Eliminatórias sem perder.':'Levou a equipa pela qualificação sem perder.',
'Fez a Bolívia ganhar do Brasil em La Paz.':'Fez a Bolívia ganhar ao Brasil em La Paz.',
'Classificou a Hungria com sobra e ganhou do Brasil por 3 a 0.':'Apurou a Hungria com folga e ganhou ao Brasil por 3-0.',
'Classificou o Irã para 2022 com sobra.':'Apurou o Irão para 2022 com folga.',
'Todo mundo só lembra da Coreia do Norte.':'Toda a gente só se lembra da Coreia do Norte.',
'Alemão de nascimento, garçom em San Francisco e técnico da seleção.':'Alemão de nascimento, empregado de mesa em São Francisco e selecionador.',
'Conduziu as Eliminatórias até o coração obrigá-lo a parar.':'Conduziu a qualificação até o coração o obrigar a parar.',
'Ganhou o Pan-Americano de 1956 com um time só de gaúchos.':'Ganhou o Pan-Americano de 1956 com uma equipa só de gaúchos.',
'Com um homem sobrando atrás.':'Com um homem de sobra atrás.',
'Espanhol do bigodão.':'Espanhol do grande bigode.',
'Lateral raçudo do Real Madrid e da seleção em duas Copas.':'Lateral aguerrido do Real Madrid e da seleção em dois Mundiais.',
'Faltou só a vaga numa Copa.':'Só faltou a vaga num Mundial.',
'Dá aula para os outros treinadores.':'Dá aulas aos outros treinadores.',
'Assume enquanto Busby se recupera de Munique.':'Assume enquanto Busby recupera de Munique.',
'Só parou no Brasil.':'Só parou frente ao Brasil.',
'Duas Copas da UEFA':'Duas Taças UEFA',
}
M=[(a,b) for a,b in F.items()]
T=[
# provas que não são o Mundial
(r'\b([Aa]) Copa das Nações',r'\1 Taça das Nações'),(r'Copa Africana de Nações','Taça das Nações Africanas'),(r'Copa Africana de (\d)',r'CAN de \1'),(r'Copa Africana','CAN'),(r'Copa da Ásia','Taça da Ásia'),(r'Copa da UEFA','Taça UEFA'),(r'Copas da UEFA','Taças UEFA'),
(r'Copa dos Campeões','Taça dos Campeões'),(r'Copa da Inglaterra','Taça de Inglaterra'),(r'Copa da Itália','Taça de Itália'),(r'Copa da Alemanha','Taça da Alemanha'),(r'Copa da Liga','Taça da Liga'),(r'Copa do Brasil','Taça do Brasil'),(r'Copa do México','Taça do México'),(r'Copa do Golfo','Taça do Golfo'),(r'Copa das Confederações','Taça das Confederações'),
(r'Copa (?=América|Ouro|Rio|Roca|Internacional)','C0PA '),
# Mundial, com o gênero certo
(r'\b([Dd])uas Copas',r'\1ois Mundiais'),(r'\bnuma mesma Copa','num mesmo Mundial'),(r'\bna mesma Copa','no mesmo Mundial'),(r'\bnuma Copa\b','num Mundial'),(r'\buma Copa\b','um Mundial'),
(r'\bà sua primeira Copa\b','ao seu primeiro Mundial'),(r'\bsua primeira Copa\b','seu primeiro Mundial'),(r'\bà primeira Copa\b','ao primeiro Mundial'),(r'\ba (sua )?primeira Copa\b','o primeiro Mundial'),(r'\bprimeira Copa\b','primeiro Mundial'),
(r'para a seu primeiro','para o seu primeiro'),(r'\b(três|quatro|cinco|Três|Quatro|Cinco) Copas seguidas',r'\1 Mundiais seguidos'),(r'Mundiais seguidas','Mundiais seguidos'),
(r'\bà Copa\b','ao Mundial'),(r'\bda Copa\b','do Mundial'),(r'\bna Copa\b','no Mundial'),(r'\bdas Copas\b','dos Mundiais'),(r'\bnas Copas\b','nos Mundiais'),(r'\ba Copa\b','o Mundial'),(r'\bCopas\b','Mundiais'),(r'\bCopa\b','Mundial'),(r'C0PA','Copa'),
# qualificação
(r'\b([Cc])lassificou\b',lambda m:'Apurou' if m[1]=='C' else 'apurou'),(r'\bclassificar\b','apurar'),(r'\bdas Eliminatórias','da qualificação'),(r'\bnas Eliminatórias','na qualificação'),(r'\bpelas Eliminatórias','pela qualificação'),(r'\bas Eliminatórias','a qualificação'),(r'\bEliminatórias','qualificação'),
(r'\brepescagem\b','play-off'),(r'\bà play-off','ao play-off'),(r'\bna play-off','no play-off'),
(r'\bàs oitavas\b','aos oitavos de final'),(r'\bnas oitavas\b','nos oitavos de final'),(r'\boitavas\b','oitavos de final'),(r'\bàs quartas de final\b','aos quartos de final'),(r'\bQuartas de final\b','Quartos de final'),(r'\bàs quartas\b','aos quartos de final'),(r'\bnas quartas\b','nos quartos de final'),(r'\bQuartas\b','Quartos de final'),(r'\bquartas\b(?! de final)','quartos de final'),(r'\bquartas de final','quartos de final'),
(r'\bàs semifinais\b','às meias-finais'),(r'\b([Ss])emifinalista',lambda m:('S' if m[1]=='S' else 's')+'emifinalista'),(r'\bsemifinal\b','meia-final'),(r'\bsemifinais\b','meias-finais'),
# campo
(r'\b([Gg])oleiro\b',lambda m:'Guarda-redes' if m[1]=='G' else 'guarda-redes'),(r'\bZagueiro central\b','Defesa central'),(r'\bzagueiro central\b','defesa central'),(r'\bZagueiro\b','Defesa central'),(r'\bzagueiro\b','defesa central'),(r'\bcentroavante recuado\b','ponta de lança recuado'),(r'\bcentroavante\b','ponta de lança'),(r'\bEx-atacante\b','Antigo avançado'),(r'\bAtacante\b','Avançado'),(r'\batacantes\b','avançados'),(r'\batacante\b','avançado'),
(r'\b[Ee]x-meia\b','antigo médio'),(r'\bcomo meia\b','como médio'),(r'\bex-ponta\b','antigo extremo'),(r'\bMaior artilheiro\b','Melhor marcador'),(r'\bArtilheiro\b','Melhor marcador'),(r'\bartilheiro\b','melhor marcador'),
(r'\bEx-goleiro\b','Antigo guarda-redes'),(r'\b[Gg]olaço\b','golaço'),(r'\bgols\b','golos'),(r'\bgol\b','golo'),(r'\bpênaltis\b','penáltis'),(r'\bcavadinha\b','panenka'),(r'com a panenka de Panenka','com o penálti à Panenka'),
(r'\bdois times\b','duas equipas'),(r'\bo melhor time\b','a melhor equipa'),(r'\bno melhor time\b','na melhor equipa'),(r'\bnum time\b','numa equipa'),(r'\bum time pequeno\b','uma equipa pequena'),(r'\btime pequeno\b','equipa pequena'),(r'\bum time jovem\b','uma equipa jovem'),(r'\bum time gaúcho\b','uma equipa gaúcha'),(r'\bum time\b','uma equipa'),(r'\bo time\b','a equipa'),(r'\bdo time\b','da equipa'),(r'\bao time\b','à equipa'),(r'\btimes\b','equipas'),(r'\btime\b','equipa'),(r'\bequipe\b','equipa'),
(r'\b([Aa])mistosos\b',lambda m:m[1]+'migáveis'),(r'\bEliminou\b','Eliminou'),
(r'\btécnico da seleção\b','selecionador'),(r'\btécnico\b','treinador'),(r'\btécnicos\b','treinadores'),(r'\bauxiliar\b','adjunto'),(r'\bAuxiliar\b','Adjunto'),(r'\bprimeiro treinador\b','primeiro treinador'),
(r'\bVice do mundo\b','Vice-campeão do mundo'),(r'\bvice do mundo\b','vice-campeão do mundo'),(r'\bVice (?=d[aoe]|africano|turco|polon|inglês|árabe|asiát)','Vice-campeão '),(r'\bvice (?=d[aoe]\b|africano|turco|polon|inglês|asiát)','vice-campeão '),(r'\b([Vv])ice (?=em|com)',r'\1ice-campeão '),(r'ao vice-campeão inglês','ao segundo lugar inglês'),(r'ao vice inglês','ao segundo lugar inglês'),
(r'\bCapitão do tetra\b','Capitão do quarto título'),(r'\bfísico do tri\b','físico do terceiro título'),(r'\btri carioca\b','tricampeão carioca'),
(r'\bGanhou da (?=[A-Z])','Ganhou à '),(r'\bGanhou do (?=[A-Z])','Ganhou ao '),(r'(\d) a (\d)\b',r'\1-\2'),
# gerúndios
(r', vencendo ',', ao vencer '),(r', goleando ',', a golear '),(r'goleando','a golear'),(r'\bganhando\b','a ganhar'),(r'\bjogando\b','a jogar'),(r'\bpassando\b','ao passar'),(r'\bsofrendo\b','a sofrer'),(r'\batacando\b','a atacar'),(r'\bescolhendo\b','a escolher'),(r'\bmesmo perdendo\b','mesmo sem'),(r'\bsobrando\b','de sobra'),
# nomes e acentos
(r'Tchecoslov','Checoslov'),(r'Tcheco\b','Checo'),(r'tcheco\b','checo'),(r'Iugosl','Jugosl'),(r'iugosl','jugosl'),(r'Irã\b','Irão'),(r'Polônia','Polónia'),(r'([Pp])olonês\b',lambda m:m[1]+'olaco'),(r'Romênia','Roménia'),(r'Eslovênia','Eslovénia'),(r'([Ss])audita',r'\1audita'),(r'Montevidéu','Montevideu'),(r'Gana\b','o Gana'),(r'Colônia','Colónia'),(r'(?<!ca)Marrocos','Marrocos'),(r'\bolimpíada','olimpíada'),(r'Atlético\b','Atlético'),(r'San Francisco','São Francisco'),(r'(\w)ônico',r'\1ónico'),(r'\bFifa\b','FIFA'),
(r'goleador','goleador'),(r'esportiv','desportiv'),(r'\bcostarriquenho\b','costa-riquenho'),
# depois das trocas: preposições, países com artigo e Europeu
(r'\bde o Gana','do Gana'),(r'\bpor o Gana','pelo Gana'),(r'quartos de final africanas','quartos de final africanos'),(r'ganhou da Espanha na de','ganhou à Espanha no de'),(r'e da Espanha no mesmo','e à Espanha no mesmo'),
(r'\bda Copa Ouro','da Gold Cup'),(r'\bCopa Ouro','Gold Cup'),(r'Copa Internacional','Taça Internacional'),(r'e da copa com','e da taça com'),(r'parar no hospital','parar ao hospital'),
(r'Fez golo no Brasil','Marcou ao Brasil'),(r'\bFez (\d-\d) na ',r'Ganhou por \1 à '),(r'\bFez (\d-\d) no ',r'Ganhou por \1 ao '),(r'6-3 na Inglaterra','6-3 à Inglaterra'),(r'Dois golos na Alemanha','Dois golos à Alemanha'),(r'\bFez (os dois|três|cinco) golos',r'Marcou \1 golos'),
(r'em cima do Brasil','frente ao Brasil'),(r'ao passar por Honduras e Haiti','depois de passar pelas Honduras e pelo Haiti'),(r'(Levou|Apurou) Honduras',r'\1 as Honduras'),(r'(Levou|Apurou) Camarões',r'\1 os Camarões'),(r'\bde Camarões','dos Camarões'),(r'(Levou|Apurou) (Senegal|Togo)',r'\1 o \2'),(r'\bde Senegal','do Senegal'),(r'Levou Gales','Levou o País de Gales'),
(r'a equipa vice-campeão','a equipa vice-campeã'),(r'Técnico linha-dura','Treinador de linha dura'),(r'\breserva de Zamora','suplente de Zamora'),(r'num Mundial só','num só Mundial'),
(r'\buma Eurocopa\b','um Europeu'),(r'\bduas Eurocopas seguidas','dois Europeus seguidos'),(r'\bà sua primeira Eurocopa','ao seu primeiro Europeu'),(r'\bda Eurocopa\b','do Europeu'),(r'\bna Eurocopa\b','no Europeu'),(r'\bà Eurocopa\b','ao Europeu'),(r'\ba Eurocopa\b','o Europeu'),(r'\bEurocopa\b','Europeu'),(r'\bEurocopas\b','Europeus'),(r'\bda Euro\b(?: de)?','do Euro'),(r'\ba Euro\b(?: de)?','o Euro'),
(r'[Dd]as Olimpíadas','dos Jogos Olímpicos'),(r'\bnas Olimpíadas','nos Jogos Olímpicos'),(r'\bna Olimpíada','nos Jogos Olímpicos'),(r'Pai do Paolo','Pai de Paolo'),(r'Irmão do Zezé','Irmão de Zezé'),(r'bola rolando','bola a rolar'),(r'Gosta de equipa que joga bonito','Gosta de equipas que jogam bonito'),(r'Faz milagre com equipa pequena','Faz milagres com equipas pequenas'),
(r'quem escalava era','quem escolhia o onze era'),(r'antes de escalar a seleção','antes de dirigir a seleção'),(r'Escala a Roménia','Escolhe o onze da Roménia'),(r'Assumiu no meio da','Assumiu a meio da'),(r'Controlador de voo','Controlador aéreo'),(r'a ganhar todos os jogos','com vitórias em todos os jogos'),(r'sem perder ponto\b','sem perder pontos'),(r'caiu para a Itália','caiu perante a Itália'),(r'Moscou','Moscovo'),(r'Gênio','Génio'),(r'\bbi inglês','bicampeão inglês'),(r'panamenho','panamiano'),(r'\bSemifinal\b','Meia-final'),(r'\bbasquete\b','basquetebol'),(r'Uzbequistão','Usbequistão'),(r'\bMarseille\b','Marselha'),(r'\bBordeaux\b','Bordéus'),(r'Chuteira de Ouro','Bota de Ouro'),(r'Israelense','Israelita'),(r'Supercopa','Supertaça'),(r'da quarta divisão até a Série A','da quarta divisão até à Série A'),
]
def conv(s):
    for a,b in M:s=s.replace(a,b)
    for a,b in T:s=re.sub(a,b,s)
    return s[0].upper()+s[1:]
if __name__=='__main__':
    k=json.load(open(D+'textos-en.json'));o={s:conv(s) for s in k}
    json.dump(o,open(D+'textos-pt-PT.json','w'),ensure_ascii=False,indent=1);open(D+'textos-pt-PT.json','a').write('\n')
    print(len(o),'textos,',sum(a!=b for a,b in o.items()),'mudam')
