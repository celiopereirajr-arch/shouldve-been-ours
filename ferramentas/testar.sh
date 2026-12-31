#!/bin/bash
# Testes principais. "rapido" roda só os dois primeiros.
cd "$(dirname "$0")/testes"; export PYTHONPATH=ptt
echo "Técnicos em todas as Copas (esperado: [537, []])"; timeout 280 python3 tec2.py | grep -F "["
echo "Carreira antiga continua jogando (esperado: ... 'copa')"; timeout 200 python3 velho36.py
[ "$1" = rapido ] && exit
echo "Equilíbrio (ppj perto de 2,19)"; timeout 580 python3 med97.py Brazil,England 12
echo "Frases sem tradução"; timeout 500 python3 falta.py | tail -20
