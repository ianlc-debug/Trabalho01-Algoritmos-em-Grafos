"""Compara o alcance para tres orcamentos distintos de custo total."""
from src.grafo import Grafo
from src.algoritmos.dijkstra import dijkstra

ORCAMENTOS = [2, 4, 6]

def executar(grafo: Grafo, origem: str) -> None:
    orcamentos = ORCAMENTOS
    predecessores, custos_minimos = dijkstra(grafo, origem)
    anteriores: set[str] = set()
    print(f"Alcance a partir de {origem}, no mesmo mapa, por custo total:")
    for orcamento in sorted(orcamentos):
        alcancaveis = {
            vertice for vertice, custo in custos_minimos.items()
            if custo <= orcamento
        }
        novas = sorted(alcancaveis - anteriores, key=str)
        print(f"\nOrcamento {orcamento}: {len(alcancaveis)} posicoes alcancaveis")
        print(", ".join(sorted(alcancaveis, key=str)))
        if anteriores:
            print(f"Novas posicoes desde o orcamento anterior: {', '.join(novas) if novas else 'nenhuma'}")
        anteriores = alcancaveis

    try:
        from src.visualizacao import desenhar_alcance_orcamentos
        desenhar_alcance_orcamentos(grafo, origem, sorted(orcamentos), predecessores, custos_minimos)
    except ModuleNotFoundError as erro:
        if erro.name in {"networkx", "matplotlib"}:
            print("Para exibir os alcances, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
        else:
            raise
