# Should've Been Ours

Todas as Copas, de 1930 a 2026. Do jeito que devia ter sido.

Escolhes uma seleção, convocas os jogadores e passas por todas as Copas do Mundo.
Os outros jogos mantêm os resultados reais. Os teus, és tu que decides.

**Jogar:** https://shouldvebeenours.vercel.app

## O que há em cada pasta

| Pasta | O que tem |
|---|---|
| `dados/jogadores/` | Um ficheiro por país, com todos os jogadores. |
| `dados/copas/` | Um ficheiro por Copa: seleções, convocados, grupos, jogos e gols reais. |
| `dados/anos.json` | O que muda em cada Copa: cor, trocas, esquema, nota, curiosidade e evolução tática. |
| `dados/esquemas.json` | Os esquemas e quanto cada posição rende em cada função. |
| `dados/paises.json` | Nome em português e cores de cada seleção. |
| `fonte/index.html` | O jogo em si. |
| `ferramentas/montar.mjs` | Confere os dados e monta o site. |
| `arquivo/` | As listas e os programas antigos, só para consulta. |

## Corrigir um jogador

1. Abre o ficheiro do país, por exemplo `dados/jogadores/Portugal.json`.
2. Muda o que está errado e grava (Commit) no ramo `main`.
3. O site atualiza sozinho. Se houver um erro de escrita, a montagem para, explica onde
   está, e o site fica na versão anterior.

```json
{"id":5589,"nome":"Exemplo","nasc":1972,"linha":"M","posicao":"PD","auge":94}
```

| Campo | O que é |
|---|---|
| `linha` | `G` goleiro, `D` defesa, `M` meio, `A` ataque |
| `posicao` | A de origem: `ZAG` `LE` `LD` · `VOL` `MC` `MO` `ME` `MD` · `PE` `PD` `SA` `CA`. Pode faltar. |
| `ala` | `true` se foi ala de verdade na carreira |
| `auge` | Força no auge, de 50 a 99, para as Copas que não jogou |
| `forca`, `de`, `ate` | Nos extras: força no auge e anos em que pode ser convocado |
| `indisponivel` | Ano a partir do qual já não pode ser chamado |
| `notas` | Força em Copas (2006 em diante) para as quais não foi convocado na vida real |
| `irmao` | O mesmo jogador com outro número, para não aparecer duas vezes |

A força em cada Copa que jogou está no ficheiro dessa Copa, em `convocados`.

## Acrescentar um jogador

Entra no fim da lista do país dele, com o `id` a seguir ao maior de todos os extras.
**Nunca apagues um jogador nem mudes um `id`:** as carreiras guardadas dependem deles.

## Montar no computador

`node ferramentas/montar.mjs` cria a pasta `publico/`. Não é preciso instalar mais nada além do Node.

Quem mexe em `fonte/index.html` tem de gerar depois `fonte/modelo.html`, a versão para navegadores
antigos, com `ferramentas/gerar_ficheiro.py` e `ferramentas/gerar_modelo.py` (têm caminhos fixos
do computador onde foram escritos).

## Fontes

- Copas até 2022: Fjelstul World Cup Database, © 2023 Joshua C. Fjelstul, Ph.D., CC BY-SA 4.0, resumida e traduzida.
- Copa de 2026: openfootball e FIFA World Cup 2026 Dataset.
- Posições e jogadores extra: Wikidata (reep), Transfermarkt (compilado por salimt e ewenme),
  marcadores de jogos de seleções (martj42) e convocações da época na Wikipédia.

Jogo original de fãs, sem ligação à FIFA nem às federações.



## De onde vêm as forças

- **2006 em diante:** nota do jogo FIFA/EA FC da época (70%) e valor de mercado no Transfermarkt antes da
  Copa (30%), postas na mesma régua. Quando não há nenhuma, a última nota conhecida, com a idade descontada.
- **Antes de 2006:** nível da seleção até à véspera da Copa (Elo com todos os jogos de seleções desde 1872),
  titularidade, gols pela seleção, Copas anteriores e idade. As estrelas têm um auge posto à mão.
- O resultado da própria Copa **não** entra na conta.

Conferência: openfootball (jogos, convocados e escalações de 1930 a 2026) e martj42/international_results.
Os programas usados estão em `arquivo/ferramentas/forcas/`. As forças são estimativas.
