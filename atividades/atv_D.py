"""Alcancabilidade sob um orcamento de custo total."""
from src.grafo import Grafo
from src.algoritmos.dijkstra import dijkstra


def executar(grafo: Grafo, origem: str, orcamento: float) -> None:
    _, custos_minimos = dijkstra(grafo, origem)
    alcancaveis = sorted(
        (vertice for vertice, custo in custos_minimos.items() if custo <= orcamento),
        key=str,
    )
    print(f"Com orcamento de custo {orcamento:g}, alcanca {len(alcancaveis)} posicoes:")
    print(", ".join(alcancaveis))
    fora = sorted(
        (vertice for vertice, custo in custos_minimos.items() if custo > orcamento),
        key=str,
    )
    print("Fora do orcamento:", ", ".join(fora) if fora else "nenhuma")
