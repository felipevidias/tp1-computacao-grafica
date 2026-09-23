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

## Preenchimento de regioes

Tambem foram implementados algoritmos classicos de preenchimento:

- Flood Fill 4-connected
- Flood Fill 8-connected
- Boundary Fill 4-connected
- Boundary Fill 8-connected

Os algoritmos utilizam a matriz logica de pixels da aplicacao.

No modo 4-connected sao considerados os quatro vizinhos ortogonais.
No modo 8-connected tambem sao consideradas as quatro diagonais.

Para utilizar:

1. crie uma regiao fechada, como um poligono ou circunferencia;
2. escolha um algoritmo no painel Preenchimento;
3. clique em um pixel interno da regiao;
4. use Limpar Fill para remover somente os preenchimentos.

## Modo Paint

A aplicacao tambem possui ferramentas de desenho livre:

- paleta de cores;
- ajuste RGB;
- pincel;
- pincel com tamanhos diferentes;
- borracha;
- conta-gotas;
- aplicar cor em objetos selecionados;
- excluir objetos selecionados;
- cores personalizadas para novos objetos;
- Flood Fill e Boundary Fill usando a cor escolhida.

O desenho livre utiliza uma camada raster separada dos algoritmos
academicos de rasterizacao. Assim, DDA e Bresenham continuam sendo
implementados e avaliados de forma independente.
