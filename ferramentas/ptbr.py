# Passa comentários e README para português do Brasil. Uso: python3 ptbr.py <repo>
import re,sys,subprocess,os
R=sys.argv[1]
M=[
(r'Corre sozinho','Roda sozinho'),(r'de ficheiros','de arquivos'),(r'\bficheiros\b','arquivos'),(r'\bficheiro\b','arquivo'),(r'\becrãs\b','telas'),(r'ao ecrã','à tela'),(r'do ecrã','da tela'),(r'no ecrã','na tela'),(r'o ecrã','a tela'),
(r'no registo da montagem','no log da montagem'),(r'no registo do Vercel','no log do Vercel'),(r'no registo','no registro'),(r'o registo','o log'),
(r'\bequipas\b','equipes'),(r'\bequipa\b','equipe'),(r'telemóvel','celular'),(r'homónimos','homônimos'),(r'Prémios','Prêmios'),(r'prémios','prêmios'),(r'prémio','prêmio'),
(r'Checoslováquia','Tchecoslováquia'),(r'Jugoslávia','Iugoslávia'),(r'Taça dos Campeões','Copa dos Campeões'),
(r'\ba pôr em prática\b','colocando em prática'),(r'está a render','está rendendo'),(r'anda a ensaiar','anda ensaiando'),(r'acaba a dizer','acaba dizendo'),(r'a pensar no','pensando no'),(r'a fazer número','fazendo número'),(r'em campo a mancar','em campo mancando'),(r'duas notas a cair','duas notas caindo'),(r'a subir para','subindo para'),(r'desenhadas a cair','desenhadas caindo'),(r'está de pé\)','está em pé)'),
(r'à esquerda, no centro','na esquerda, no centro'),(r' até ao ',' até o '),(r'Até ao ','Até o '),(r' até à ',' até a '),(r'lá está\b','já está'),(r'lá estão\b','estão lá'),(r'lá estava\b','já estava'),(r'lá esteve\b','esteve lá'),(r'lá joga\b','joga lá'),(r'lá foi\b','foi para lá'),(r'lá se via','se via lá'),
(r'na baliza','no gol'),(r'à partida','de início'),(r'\bteto\b','teto'),(r'suplentes','reservas'),(r'baralha-os','confunde os adversários'),(r'ensina-lhes','ensina a eles'),(r'tempo de paragem','tempo parado'),(r'de rastos','esgotado'),(r'ao passar o rato','ao passar o mouse'),(r'não tem rato','não tem mouse'),(r'por baixo das','embaixo das'),(r'castanho','marrom'),(r'ganhar à justa a','ganhar apertado de'),(r'a meias','meio a meio'),(r'Separador da','Aba da'),(r'pespontos','costuras'),(r'noutro\b','em outro'),(r'noutra\b','em outra'),(r'A meio da época','No meio da temporada'),(r'a meio de cada','no meio de cada'),(r'da época e, na virada','da temporada e, na virada'),(r'De entre os','Entre os'),(r'ganha uma vez','ganha uma vez'),(r'pelas épocas','pelas temporadas'),(r'fim de uma época','fim de uma temporada'),(r'clube, época,','clube, temporada,'),(r'Épocas e mudanças','Temporadas e mudanças'),
(r'nos teus o que','nos seus o que'),(r'dos teus','dos seus'),(r'os teus','os seus'),(r'Na tua','Na sua'),(r'\bda tua\b','da sua'),(r'a tua','a sua'),(r'as tuas','as suas'),(r'não são teus','não são seus'),(r'teu jogo','seu jogo'),(r'O teu troca','O seu troca'),(r'jogador teu','jogador seu'),(r'que jogaste','que você jogou'),(r'que escreveste','que você escreveu'),(r'em que não jogas','em que você não joga'),(r'contigo','com você'),(r'tu mereces','você merece'),(r'abaixo te chama','abaixo chama você'),
(r'guarda-a\b','guarda'),(r'junta-o à','junta à'),(r'lê-a à sua','lê à sua'),(r'aproximam-se','se aproximam'),(r'reforçam-se','se reforçam'),(r'apertam-se','ficam apertadas'),(r'resolvem-se sozinhas','se resolvem sozinhas'),(r'detalham-se','são detalhadas'),(r'guardam-se','são guardadas'),(r'Guarda-se','Fica guardada'),(r'mede-se','é medido'),(r'monta-se','é montado'),(r'somam-se','se somam'),(r'puxam-se','se puxam'),(r'deduz-se','é deduzido'),(r'divide-se','se divide'),(r'escolhe-se antes','é escolhido antes'),(r'escolhe-se um','se escolhe um'),(r'escolhe-se se','você escolhe se'),(r'responde-se com','a resposta é com'),(r'leva-se quem','vai quem'),(r'sabe-se quantas','se sabe quantas'),(r'sente-a por inteiro','sente por inteiro'),(r'joga-se','se joga'),(r'devolve-lhes','devolve a elas'),(r'dá-se','se dá'),(r'separa-os','separa os dois'),(r'segue a mesma conta','segue a mesma conta'),
(r'têm de ','têm que '),(r'\btem de ','tem que '),(r'precisa de ter','precisa ter'),(r'dão jeito','ajudam'),(r'já ninguém pode','ninguém mais pode'),(r'já não diz','não diz mais'),(r'já não há gente que chegue','não há mais gente suficiente'),(r'já não couberem','não couberem mais'),(r'bater certo','bater'),(r'mais depressa se aprende','mais rápido se aprende'),(r'melhor lhe serve','rende melhor'),(r'lhe aparece pela frente','aparece na frente dele'),(r'lhe deu','deu a ele'),(r'lhes serve','serve a eles'),(r'lhes passam','passam a eles'),(r'até a data','até a data'),(r'\bentrou mesmo\b','entrou de verdade'),(r'por norma','em geral'),(r'larga primeiro a bola','primeiro para de jogar'),(r'os onzes reais','os times titulares reais'),(r'Os onzes reais','Os times titulares reais'),(r'Os onze que melhor servem ao','Os onze que melhor servem ao'),
(r'\ba sério\b','de verdade'),(r'a seguir ao','logo depois do'),(r'postas? à mão',lambda m:m.group(0).replace('post','colocad')),(r'posto à mão','colocado à mão'),(r'Acrescentar','Adicionar'),(r'acrescentado','adicionado'),(r'acrescentou','adicionou'),(r'acrescenta\b','adiciona'),
]
def tr(t):
    for a,b in M:t=re.sub(a,b,t)
    return t
for f in subprocess.check_output(['git','-C',R,'ls-files','-z']).decode().split('\0'):
    if not f or not re.search(r'\.(m?js|py|css|html|md)$',f) or f.startswith(('claude/','publico/','arte/')) or 'modelo.html' in f:continue
    p=os.path.join(R,f);s=open(p,encoding='utf8',newline='').read();o=[]
    for l in s.split('\n'):
        if f.endswith('.md'):l=tr(l)
        elif re.match(r'\s*(//|#(?![a-z]+[{. ,:]))',l) and not f.endswith('.css'):l=tr(l)
        else:
            m=re.match(r'(.*[;}{,)] )(// [^`]*)$',l)
            if m and 'http' not in m.group(2):l=m.group(1)+tr(m.group(2))
        o.append(l)
    n='\n'.join(o)
    if n!=s:open(p,'w',encoding='utf8',newline='').write(n);print(f)
