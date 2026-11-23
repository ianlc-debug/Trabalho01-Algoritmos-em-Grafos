# Trabalho 1 — Exploração e navegação em ambientes de jogos

Disciplina: ECO0046 — Algoritmos em Grafos (UFC — 2026.2)

Equipe 3: Francisco Antonio Paiva de Sousa; Ian Lopes Costa; Renato Ferreira Gomes Rodrigues

## Descrição

Este projeto modela um ambiente de jogo como um digrafo ponderado. Os vértices representam posições do mapa, os arcos representam movimentos permitidos e os pesos positivos dos arcos representam o custo do movimento. O custo de um arco corresponde ao terreno da posição de chegada.

O programa implementa busca em profundidade (DFS), busca em largura (BFS) e Dijkstra, além de atividades e experimentos para comparar rotas, custos e posições alcançáveis.

## Mapas

Os mapas ficam em `data/` e são carregados dos arquivos JSON.

- `mapa_padrao.json`: grade de 5 × 5 com o obstáculo C3, 24 posições transitáveis e custos de terreno Grama = 1, Terra = 2 e Pedra = 3. Inclui a passagem orientada A1 → B2.
- `mapa_bloqueios.json`: variante com passagens bloqueadas e E5 isolado.

Os arcos são direcionados: a existência de `u → v` não implica a existência de `v → u`.

## Algoritmos

- DFS visita as posições alcançáveis a partir da origem e pode recuperar uma rota, sem garantir que ela tenha o menor número de movimentos ou o menor custo.
- BFS encontra uma rota com o menor número de arcos. Ela conta cada arco como um movimento e não considera os pesos para escolher a rota.
- Dijkstra encontra rotas de menor custo total. O algoritmo é adequado porque todos os custos dos arcos são positivos.
- Na atividade D e no experimento 2, Dijkstra calcula o custo mínimo da origem até cada posição. O orçamento limita a soma dos custos dos movimentos.

## Atividades obrigatórias

1. A — Exploração e alcançabilidade: usa DFS para listar posições alcançáveis e recuperar uma rota entre origem e destino.
2. B — Menor número de movimentos: compara a rota do DFS com a rota de menor número de arcos encontrada pelo BFS; exibe movimentos e custos.
3. C — Menor custo total: usa Dijkstra para recuperar uma rota de custo mínimo.
4. D — Alcance com orçamento de custo: lista as posições cujo custo mínimo desde a origem não ultrapassa o orçamento informado.

## Experimentos mínimos

1. DFS, BFS, Dijkstra e destino inalcançável: compara os algoritmos de A1 a E5 no mapa padrão e demonstra E5 inalcançável no mapa com bloqueios. No mapa padrão, os resultados são: DFS — 16 movimentos e custo 37; BFS — 7 movimentos e custo 16; Dijkstra — 7 movimentos e custo 13.
2. Alcance com três orçamentos de custo: após selecionar o mapa, o programa escolhe automaticamente A1 como origem e utiliza os orçamentos 2, 4 e 6. Dijkstra é executado para calcular os custos mínimos; o programa mostra as posições alcançáveis em cada orçamento e uma figura comparativa.
3. Bloqueio e liberação de passagens: compara BFS e Dijkstra antes e depois de duas alterações. Primeiro, bloqueia A1 → B1 no mapa padrão, para a rota de A1 a B1. Depois, libera A1 → B2 no mapa com bloqueios, para a rota de A1 a B2. As figuras mostram os mapas completos e as rotas antes e depois.

As figuras são exibidas na tela e não são salvas pelo programa. Quando uma figura estiver aberta, feche-a para continuar a execução e ver as próximas saídas.

## Pré-requisitos

- Python 3.10 ou superior.
- `pip` e o módulo `venv`.

As dependências de visualização são listadas em `requirements.txt` (incluindo NetworkX e Matplotlib). Os algoritmos e as saídas de texto podem ser usados sem gerar as figuras; para exibir mapas e rotas, instale as dependências.

## Instalação e execução

Abra um terminal na pasta raiz do projeto e crie um ambiente virtual.

No Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python executar.py
```

No Linux ou macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python executar.py
```

O programa apresenta um menu principal com as opções de navegação, atividades, experimentos e desenho de mapa. Siga as solicitações no terminal. Nas atividades A, B e C, escolha o mapa, a origem e o destino. Na atividade D, escolha o mapa, a origem e um orçamento inteiro de custo. No experimento 2, escolha apenas o mapa; a origem e os três orçamentos são definidos pelo programa.

## Estrutura do projeto

```text
atividades/       Implementação das atividades A, B, C e D
data/             Mapas em formato JSON
experimentos/     Implementação dos três experimentos mínimos
src/algoritmos/   Implementações de DFS, BFS e Dijkstra
src/grafo.py      Representação do digrafo ponderado
src/visualizacao.py Geração e exibição de mapas e rotas
executar.py       Menu principal do programa
requirements.txt  Dependências Python
```
