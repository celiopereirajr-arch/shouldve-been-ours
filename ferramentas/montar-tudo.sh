#!/bin/bash
# Monta o jogo depois de mexer em fonte/index.html, nos dados ou nas línguas. Não publica nada.
set -e
R=/home/claude/shouldve-been-ours; cd /home/claude/idi; python3 gera.py | grep -v " ok " || true
cd $R; python3 ferramentas/ptbr.py . >/dev/null; cp fonte/index.html /home/claude/copa/g/index.html; node ferramentas/montar.mjs /home/claude/copa/g/dados.js
python3 ferramentas/gerar_arquivo.py >/dev/null; python3 ferramentas/gerar_modelo.py | grep -o "returncode=0"
echo "Para o artefato: /home/claude/copa/g/index.html e dados.js"; git status --short | head
