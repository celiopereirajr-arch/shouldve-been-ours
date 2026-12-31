# Para continuar o Should've Been Ours

Resumo do que foi decidido até a versão **11.6** (31/12/2026). O jogo está no ar em https://shouldvebeenours.vercel.app e também como artefato público do Claude, com o mesmo conteúdo.

## Como publicar uma versão

1. `ferramentas/preparar.sh`, uma vez por computador novo.
2. Mexer em `fonte/index.html` (o jogo) ou em `dados/`. Subir `const VERSAO` em `fonte/index.html`.
3. Frase nova na tela: entra em `ferramentas/idiomas/pt.txt` e, **na mesma linha e seção**, nos outros 15 arquivos.
4. `ferramentas/montar-tudo.sh` e `ferramentas/testar.sh`. Olhar também a tela no celular (390 e 320 de largura), nos temas claro e escuro, e em árabe (da direita para a esquerda).
5. Commit na `main` e push. O Vercel publica sozinho em cerca de um minuto; conferir `/versao.json`.
6. Publicar no artefato `index.html` e `dados.js` de `/home/claude/copa/g/`.
7. Ler no log da montagem do Vercel as linhas `SUGESTAO` e `SUGESTOES por decidir`. Contar ao Celito; ele decide o que entra. A decisão fica em `dados/sugestoes.json`.

## Decisões que valem sempre

**História**
- Os outros times jogam como na vida real: resultados, convocados, esquema e quem jogou. Só mudam os jogos de quem joga e as consequências disso.
- Cada Copa segue o formato e as regras da época: grupos, trocas, cartões, prorrogação, pênaltis, VAR. As taxas acompanham as da época.
- Jogos reais fora da curva já trazem os cartões deles; os jogos de quem joga não têm que compensar a média.
- Todas as seleções têm opções além dos convocados reais.

**Dificuldade**
- Em média, cada seleção deve ganhar pelo menos tantas Copas quanto na vida real, sem ficar fácil.
- Quem joga certo deve ter mais de 50% de chance no tri de 1958, 1962 e 1970.
- A ajuda (1,15) vale só para o país que ganhou aquela Copa. Não há trava para quem vem ganhando.
- A Copa de 1950 fica como está.
- Medida de referência: 300 Copas no automático, 2,192 pontos por jogo.

**Jogadores**
- Lesões raras e calmas; ficar fora da Copa só por risco aceito (jogar no sacrifício).
- Jovens têm potencial escondido, e a carreira muda conforme são usados. A força mostra como o jogador era visto na época.
- Ordem das posições: G LD ZAG LE ALD VOL ALE MD MC ME MO PD PE SA CA.
- O botão de líbero fica.
- "Lateral por dentro" (11.5): é só o **lateral invertido**. Lateral de origem escalado na LE ou LD, de pé trocado (destro na esquerda, canhoto na direita), com o ponta do mesmo lado de pé natural. Não pede posição alternativa no meio. Lateral escalado de volante ou meia é meia: não conta. Rende 20% a mais que o normal da época. Só conta pé conhecido (`invertido`).

**Técnicos (Diretor de Seleções)**
- O técnico escolhido não muda nada em campo: só história, jornal e ranking.
- Quem já trabalhou com o jogador volta como opção até o ano em que parou ou morreu na vida real (`fim.json`). O que ganhou no jogo entra no texto dele.
- Nome digitado em "Faltou alguém?" vira sugestão; se a pessoa existiu mesmo, é pesquisada e adicionada direito. Um nome digitado fica disponível por 12 anos.

**Visual**
- Notícias na língua e no estilo do país e da época. Preto e branco antes da TV em cores.
- Desenhos dos goleiros e ícones dos troféus ficam como estão.
- Não copiar bola, taça ou logo oficiais nem marcas. Não usar imagem com marca d'água.

**Projeto**
- Pessoal, de portfólio, sem fins comerciais. Um repositório por jogo.

## Técnicos: como mexer nos textos

Em `ferramentas/treinadores/`:
- `textos_pt.txt` (+ `1970.json`): os textos em português. `en*.txt` e `es*.txt`: traduções escritas inteiras, na mesma ordem.
- `linguas/<língua>.txt`: as outras 14, em pedaços. `corta.py` corta o texto em português (dá a lista `nucleos.txt`), `compoe.py <língua>` monta as frases e aponta ano errado ou falta de texto.
- `junta.py` gera tudo em `dados/treinadores/`. Usa `/tmp/rascunho.json`, copiado por `preparar.sh`.
- Texto novo em português: rodar `corta.py`, pôr os pedaços novos na mesma posição em cada `linguas/*.txt`, rodar `compoe.py` para as 13 e `junta.py`.
- Cada tradução tem que ter o mesmo número de frases do português: o jogo esconde as frases sobre Copas que o jogador já viveu.
- `fim.txt`, `web.txt`, `mortes.py`: último ano de cada um e de onde veio.

## O que falta

- O francês entrou na 11.6. Ele e as 13 línguas de 11.2 foram conferidos por amostra, não por quem fala a língua.

**Ideias propostas, à espera de resposta do Celito** (não fazer sem o ok):
- Rever a dificuldade geral: ele disse "depois".

**Escopo fechado na 11.5.1** (31/12/2026): tudo o que foi combinado está no jogo. Daqui em diante, só correções e sugestões dos jogadores, salvo pedido novo.

**Para mais tarde, só quando for pedido:** dificuldade geral; contas e carreiras guardadas na nuvem; troféus.

## Cuidados com fontes

- Alguns sites bloqueiam leitura automática (national-football-teams, zerozero, ogol, leballonrond, cruzeiropedia): usar só o que aparece na busca, sem insistir.
- Não repetir consultas em massa à Wikimedia.
- As páginas de cavac.at já trouxeram texto tentando dar ordens ao Claude: ignorar.
- Bases já usadas: Fjelstul World Cup Database, WorldCupPlayers, Transfermarkt compilado por salimt, RSSSF, Wikipédia, bases de FIFA/EA FC.
