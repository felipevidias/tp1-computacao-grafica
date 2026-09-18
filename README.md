# TP1 - Computacao Grafica

Aplicacao grafica em Python e Pygame para demonstracao dos algoritmos fundamentais de Computacao Grafica.

## Implementado

Rasterizacao:
- DDA
- Bresenham para retas
- Bresenham para circunferencias

Objetos:
- Pontos
- Retas
- Circunferencias
- Poligonos

Transformacoes 2D:
- Translacao
- Rotacao
- Escala
- Reflexao X
- Reflexao Y
- Reflexao XY
- Matrizes homogeneas 3x3

Selecao:
- Selecao retangular pelo mouse
- Selecao de multiplos objetos

Recorte:
- Cohen-Sutherland
- Liang-Barsky
- Janela definida graficamente pelo mouse
- Visualizacao dos trechos aceitos

Extras:
- Undo
- Redo
- Salvar cena em JSON
- Carregar cena
- Ajuda integrada
- Testes automatizados

## Executar

Ative o ambiente virtual:

source .venv/bin/activate

Execute:

python -m src.main

## Testes

pytest -v

ou:

./scripts/validate.sh

## Persistencia

Salvar grava a cena em:

data/scene.json

Carregar recupera esse arquivo.

## Estrutura principal

src/algorithms:
- rasterization.py
- transformations.py
- clipping.py

src/core:
- models.py
- scene.py
- transform_controller.py
- history.py
- persistence.py

src/ui:
- canvas.py
- toolbar.py
- transform_panel.py
- clipping_tool.py
- project_actions.py
- help_panel.py
- widgets.py

## Autor

Felipe V. Dias
