# Should've Been Ours

Todas as Copas, de 1930 a 2026. Do jeito que devia ter sido.

Você escolhe uma seleção, convoca os jogadores e passa por todas as Copas do Mundo.
Os outros jogos mantêm os resultados reais. Os seus, quem decide é você.

**Jogar:** https://shouldvebeenours.vercel.app

## O que há em cada pasta

| Pasta | O que tem |
|---|---|
| `dados/jogadores/` | Um arquivo por país, com todos os jogadores. |
| `dados/copas/` | Um arquivo por Copa: seleções, convocados, grupos, jogos e gols reais. |
| `dados/escalacoes/` | Um arquivo por Copa: quem começou cada jogo real, em que esquema e em que lugar. Os adversários entram assim. |
| `dados/treinadores/` | Os técnicos: `opcoes.json` (quem pode ser escolhido em cada Copa), `reais.json` (quem dirigiu cada seleção), `fim.json` (último ano de cada um no banco) e `textos-<língua>.json` (as traduções). |
| `dados/anos.json` | O que muda em cada Copa: cor, trocas, esquema, nota, curiosidade e evolução tática. |
| `dados/esquemas.json` | Os esquemas e quanto cada posição rende em cada função. |
| `dados/paises.json` | Nome em português e cores de cada seleção. |
| `fonte/index.html` | O jogo em si. |
| `ferramentas/montar.mjs` | Confere os dados e monta o site. |
| `arquivo/` | As listas e os programas antigos, só para consulta. |

## Corrigir um jogador

1. Abra o arquivo do país, por exemplo `dados/jogadores/Portugal.json`.
2. Mude o que está errado e salve (Commit) na branch `main`.
3. O site atualiza sozinho. Se houver um erro de escrita, a montagem para, explica onde
   está, e o site fica na versão anterior.

```json
{"id":5589,"nome":"Exemplo","nasc":1972,"linha":"M","posicao":"PD","auge":94}
```

| Campo | O que é |
|---|---|
| `linha` | `G` goleiro, `D` defesa, `M` meio, `A` ataque |
| `posicao` | A de origem: `ZAG` `LE` `LD` · `VOL` `MC` `MO` `ME` `MD` · `PE` `PD` `SA` `CA`. Pode ficar de fora. |
| `tambem` | Outras funções em que jogou de verdade, como `["LD"]`. Rende quase como na de origem |
| `ala` | `true` se foi ala de verdade na carreira |
| `pe` | `direito`, `esquerdo` ou `os dois`. Se não se sabe, o campo não aparece |
| `auge` | Força no auge, de 50 a 99, para as Copas que não jogou |
| `forca`, `de`, `ate` | Nos extras: força no auge e anos em que pode ser convocado |
| `indisponivel` | Ano a partir do qual não pode mais ser chamado |
| `notas` | Força em Copas para as quais não foi convocado na vida real |
| `margem` | Quanto se esperava que ainda crescesse nessa Copa (até 24 anos), do potencial do FIFA da época. Sem ela, o jogo usa o típico da idade |
| `irmao` | O mesmo jogador com outro número, para não aparecer duas vezes |
| `boneco` | Só nos goleiros: qual desenho aparece nos pênaltis (`b` ou `c`; sem o campo, o primeiro). É só o desenho, não um dado sobre a pessoa |

A força em cada Copa que jogou está no arquivo dessa Copa, em `convocados`.

## Adicionar um jogador

Ele entra no fim da lista do país, com o `id` logo depois do maior de todos os extras.
**Nunca apague um jogador nem mude um `id`:** as carreiras salvas dependem deles.

## Montar no computador

`node ferramentas/montar.mjs` cria a pasta `publico/`. Só precisa do Node.

Quem mexe em `fonte/index.html` tem que gerar depois `fonte/modelo.html`, a versão para navegadores
antigos: `ferramentas/preparar.sh` (uma vez) e `ferramentas/montar-tudo.sh`. Os testes estão em
`ferramentas/testar.sh`. Para continuar o projeto, ver `CONTINUAR.md`.

## Fontes

- Copas até 2022: Fjelstul World Cup Database, © 2023 Joshua C. Fjelstul, Ph.D., CC BY-SA 4.0, resumida e traduzida.
- Copa de 2026: openfootball e FIFA World Cup 2026 Dataset.
- Posições e jogadores extra: Wikidata (reep), Transfermarkt (compilado por salimt e ewenme),
  marcadores de jogos de seleções (martj42) e convocações da época na Wikipédia.

Jogo original de fãs, sem ligação com a FIFA nem com as federações.



## De onde vêm as forças

- **2006 em diante:** nota do jogo FIFA/EA FC da época (70%) e valor de mercado no Transfermarkt antes da
  Copa (30%), colocadas na mesma régua. Quando não há nenhuma, a última nota conhecida, com a idade descontada.
- **1998 e 2002:** o anterior, mais as notas dos jogos da época: Championship Manager 97/98 (`baskeyx/cm9798`) e, para
  2002, a lista publicada dos melhores do Championship Manager 01/02 (boss0102.com). Quem não está nessa lista fica entre
  o CM 97/98 e a primeira nota FIFA, com a idade descontada. Só as forças calculadas estão aqui, não as bases dos jogos.
- **1930 a 1994:** nível da seleção até a véspera (Elo com todos os jogos, amistosos e eliminatórias incluídos),
  titularidade, jogos e gols pela seleção, força do clube, Copas anteriores e idade. As estrelas têm um auge colocado à mão.
- **Prêmios até 2002:** votos da Bola de Ouro desde 1956 (`matiasandina/ballon-d-ata`), Rei da América desde 1971,
  eleição do século da IFFHS (RSSSF) e as seleções da Copa feitas pela imprensa e pela FIFA (Wikipédia).
- Quem não tem prêmio, nota da época nem auge colocado à mão não passa à frente dos craques.
- O resultado da Copa **não** entra na conta, mas os prêmios individuais dessa Copa entram.
- **Clubes:** Elo com as ligas europeias e a Copa dos Campeões (`jalapic/engsoccerdata`) e, com ele, os títulos e vices
  dos anos anteriores à Copa: Paulista, Carioca, Mineiro, Gaúcho, Argentina, Uruguai, Libertadores, URSS, Hungria,
  Tchecoslováquia, Iugoslávia, Áustria, Portugal, Alemanha até 1963 e RDA (Wikipédia; o Uruguai, da RSSSF e campeoesdofutebol.com.br). Listas em
  `arquivo/ferramentas/forcas/ligas.py`. Fora desses países o clube só conta se tiver resultados europeus.
- **Bola de Prata da Placar**, de 1970 a 2002.
- **1930 a 1950:** quem a imprensa e os historiadores destacaram. Em 1930, o levantamento de seleções publicadas feito por
  wim04 no BigSoccer; em 1934, 1938 e 1950, as equipes de L'Auto, Marca/Il Tifone e Nick Holt e as notas reunidas por Rob
  Fielder. Os níveis de 1934 a 1950 são interpretação nossa dessas listas (`antigas.py`).
- **Campeões conferidos** em duas fontes: Wikipédia e RSSSF (URSS, Hungria, Iugoslávia, Áustria, Alemanha, Argentina,
  Uruguai e Libertadores), campeonato.net, campeoesdofutebol.com.br, itatiaia e esportelandia (estaduais).
- **Segunda opinião (1950 a 2002):** os overalls do jogo 7 a 0, catalogados em `msthephano-png/7a0_overall`, puxam a força
  de cada um até um terço da diferença. As notas desse jogo não são copiadas para cá.

Conferência: openfootball (jogos, convocados e escalações de 1930 a 2026) e martj42/international_results.
Os programas usados estão em `arquivo/ferramentas/forcas/`. As forças são estimativas.

## Tendências

`dados/tendencias.json` guarda, pelo `id`, o que a carreira real diz de cada jogador em quatro pontos: `cartoes`, `gols`, `lesoes` e `penaltis`, de -2 a 2, comparando com os da mesma posição e época. Quem não aparece é neutro. Para corrigir, mude só o número, com fonte. Os dados vêm do Transfermarkt compilado por salimt, das notas do CM 97/98 e 01/02, da RSSSF, da IFFHS, da Sports Illustrated e dos jogos das Copas.

## Línguas

O jogo é escrito em português e traduzido na hora de aparecer na tela, para 17 línguas, entre elas o português de Portugal. As bandeiras do seletor são do [flag-icons](https://github.com/lipis/flag-icons) (MIT). As carreiras são guardadas sempre em português, por isso dá para trocar de língua no meio.

- `dados/idiomas/pt.json`: a lista das frases do jogo.
- `dados/idiomas/<língua>.json`: cada frase em português e a sua tradução.
- `ferramentas/treinadores/linguas/<língua>.txt`: os textos dos técnicos traduzidos em pedaços; `compoe.py <língua>` monta as frases e `junta.py` gera os arquivos.

Para corrigir uma tradução, mude só o texto da direita. As marcas `{1}`, `{2}`, `{n1}`… são os números e os nomes: podem trocar de lugar, mas têm que ficar todas. Onde houver `¦`, são as formas do plural (singular ou dual ¦ poucos ¦ muitos). O `montar.mjs` avisa se faltar uma frase e recusa se faltar uma marca.

## Escalações reais

`dados/escalacoes/<ano>.json` tem um jogo por linha. `onzes` segue a ordem do esquema: goleiro, defesa, meio e ataque, sempre da esquerda para a direita. `liberos` leva o id do líbero, ou 0.

- **Quem jogou**: 1930 a 1966 do conjunto público WorldCupPlayers, 1970 a 2022 do Fjelstul World Cup Database, 2026 do FIFA World Cup 2026 Dataset.
- **Esquemas de 1970 em diante**: contados a partir da posição de cada titular no jogo.
- **Esquemas até 1966**: por seleção, a partir do que se conhece da época. Onde não há fonte, fica o esquema mais comum desse ano.

## Sugestões de jogadores e técnicos

Quem adiciona um jogador ou um técnico à mão no site manda também o nome para uma lista privada (Vercel Blob `sbo-sugestoes`), sem dizer quem mandou: `api/sugestao.mjs`.
A cada montagem, `ferramentas/sugestoes.mjs` escreve no log do Vercel as que faltam decidir (linhas `SUGESTAO {…}`) e apaga as que já estão em `dados/sugestoes.json`, com `{"chave":"…","decisao":"adicionado" ou "recusado"}`.
Rotina: ler o log de cada atualização, decidir com o Celito e registrar a decisão.

## Técnicos

Antes de cada Copa, quem joga escolhe o técnico da sua seleção. Ele não muda nada em campo: aparece na notícia, na História e no ranking.
Um técnico escolhido volta como opção nas Copas seguintes, até o ano que está em `fim.json`.

- **Quem dirigiu cada seleção nas Copas:** Fjelstul World Cup Database até 2022; 2026 e os outros técnicos de cada ciclo, Wikipédia e RSSSF.
- **O que já foi conferido e o que falta:** `ferramentas/treinadores/conferidos.txt`.
