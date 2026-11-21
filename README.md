# Trabalho 1 — Exploração e Navegação em Ambientes de Jogos

**Disciplina:** ECO0046 — Algoritmos em Grafos (UFC — 2026.2)  
**Equipe 3:** Francisco Antonio Paiva de Sousa; Ian Lopes Costa; Renato Ferreira Gomes Rodrigues

---

## Descrição

Modelagem de um ambiente navegável de jogo como um **digrafo ponderado** com custos positivos associados ao movimento/chegada em diferentes terrenos (`Grama = 1`, `Terra = 2`, `Pedra = 3`), obstáculos e passagens direcionadas (mão única). O projeto compara o comportamento dos algoritmos **DFS**, **BFS** e **Dijkstra**, incluindo análise de alcance sob orçamento limitado ($B$) e alterações dinâmicas no mapa.

---

## Pré-requisitos

* **Python 3.10+**
* `pip` e módulo `venv` instalados no sistema

---

## Configuração do Ambiente e Instalação

1. **Clone o repositório e acesse a pasta do projeto:**

   ```bash
   git clone https://github.com/ianlc-debug/Trabalho01-Algoritmos-em-Grafos.git
   cd Trabalho01-Algoritmos-em-Grafos
   ```

2. **Crie e ative um ambiente virtual isolado (`.venv`):**

   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

3. **Instale as dependências do projeto:**

   ```bash
   pip install -r requirements.txt
   ```

   *(Nota: As bibliotecas `networkx` e `matplotlib` são necessárias para a renderização gráfica do mapa. O modo em linha de comando funciona também sem elas.)*

---

## Como Executar

Com o ambiente virtual ativo, execute o programa interativo a partir da raiz do projeto:

```bash
python3 executar.py
```

Durante a execução, você poderá:
1. Escolher entre o **Mapa padrão** ou o **Mapa com bloqueios**;
2. Optar por visualizar o desenho do grafo (`s/N`);
3. Definir a posição de **origem** (padrão: `A1`) e **destino** (padrão: `E5`);
4. Executar individualmente **DFS**, **BFS**, **Dijkstra** ou **comparar os três algoritmos** lado a lado.

---

## Execução dos Módulos de Atividades e Experimentos

Quando implementados, os scripts individuais devem ser executados a partir da raiz utilizando a flag `-m` para preservar os imports de `src`:

```bash
python3 -m atividades.atv_A
python3 -m experimentos.exp_1
```