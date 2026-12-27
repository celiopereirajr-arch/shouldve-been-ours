# Should've Been Ours

Todas as Copas, de 1930 a 2026. Do jeito que devia ter sido.

Escolhes uma seleção, convocas os jogadores e passas por todas as Copas do Mundo.
Os outros jogos mantêm os resultados reais. Os teus, és tu que decides.

**Jogar:** https://shouldvebeenours.vercel.app

## O que há em cada pasta

| Pasta | O que tem |
|---|---|
| `publico/` | O site pronto. É esta pasta que o Vercel publica. |
| `fonte/` | O jogo que se edita: `index.html` (tudo o que o jogo faz) e `dados.js` (jogadores e Copas). |
| `dados/` | As listas escritas em texto: forças, posições e jogadores extra. |
| `ferramentas/` | Os programas em Python que juntam as fontes e geram `dados.js` e `publico/`. |
| `arte/` | Logo e ícone. |

## Como publicar uma mudança

Cada envio para o ramo `main` pode ser publicado pelo Vercel, com o repositório ligado ao projeto.

## Cuidado com as carreiras guardadas

As carreiras guardam os jogadores pela **posição na lista**. Em `dados/extras.txt` e
`dados/extras2.txt`, acrescenta sempre no fim. Nunca apagues nem mudes a ordem das linhas.

## Notas

- As ferramentas têm caminhos fixos do computador onde foram escritas (`/home/claude/...`).
  Para as correr noutro sítio, é preciso mudar esses caminhos e baixar as fontes abaixo.
- As forças dos jogadores são estimativas.

## Fontes

- Copas até 2022: Fjelstul World Cup Database, © 2023 Joshua C. Fjelstul, Ph.D., CC BY-SA 4.0, resumida e traduzida.
- Copa de 2026: openfootball e FIFA World Cup 2026 Dataset.
- Posições e jogadores extra: Wikidata (reep), Transfermarkt (compilado por salimt e ewenme),
  marcadores de jogos de seleções (martj42) e convocações da época na Wikipédia.

Jogo original de fãs, sem ligação à FIFA nem às federações.
