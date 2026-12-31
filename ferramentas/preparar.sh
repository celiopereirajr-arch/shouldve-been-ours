#!/bin/bash
# Prepara um computador novo para mexer no jogo. Os programas usam caminhos fixos em /home/claude:
# aqui eles viram atalhos para as pastas do repositório. Rodar uma vez por conversa.
set -e
R=$(cd "$(dirname "$0")/.." && pwd); B=/home/claude; mkdir -p $B/copa/g $B/solo/f $B/site
[ "$R" = $B/shouldve-been-ours ] || ln -sfn "$R" $B/shouldve-been-ours
liga(){ [ -e "$2" ] || ln -s "$1" "$2"; }
liga $R/ferramentas/testes $B/t; liga $R/ferramentas/idiomas $B/idi
liga $R/ferramentas/treinadores $B/tec; liga $R/arte/logo $B/logo
cp $R/ferramentas/treinadores/rascunho.json /tmp/rascunho.json
[ -d $B/solo/f/node_modules ] || (cp $R/ferramentas/fontes-web/package*.json $B/solo/f/; cd $B/solo/f; npm ci --no-audit --no-fund >/dev/null)
python3 -c "import playwright,PIL" 2>/dev/null || pip install --break-system-packages -q playwright pillow
ls /opt/pw-browsers/chromium-*/chrome-linux*/chrome >/dev/null 2>&1 || echo "AVISO: falta o Chromium em /opt/pw-browsers (os testes e a imagem de compartilhar usam esse caminho)"
cd $R; cp fonte/index.html $B/copa/g/index.html; node ferramentas/montar.mjs ../copa/g/dados.js 2>/dev/null || node ferramentas/montar.mjs $B/copa/g/dados.js
echo "Pronto."
