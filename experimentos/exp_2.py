"""Compara alcance para dois orcamentos de movimentos."""
from src.grafo import Grafo
from src.algoritmos.bfs import bfs


def executar(grafo: Grafo, origem: str, orcamento_a: int, orcamento_b: int) -> None:
    _, distancias = bfs(grafo, origem)
    for orcamento in (orcamento_a, orcamento_b):
        alcancaveis = sorted(
            (v for v, d in distancias.items() if d <= orcamento), key=str
        )
        print(f"\nOrcamento {orcamento}: {len(alcancaveis)} posicoes")
        print(", ".join(alcancaveis))
    print("\nAs distancias sao calculadas uma vez por BFS; os dois orcamentos usam o mesmo mapa e a mesma origem.")
