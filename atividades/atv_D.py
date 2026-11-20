"""Alcancabilidade sob um orcamento de movimentos."""
from src.grafo import Grafo
from src.algoritmos.bfs import bfs


def executar(grafo: Grafo, origem: str, orcamento: int) -> None:
    _, distancias = bfs(grafo, origem)
    alcancaveis = sorted(
        (vertice for vertice, distancia in distancias.items() if distancia <= orcamento),
        key=str,
    )
    print(f"Com orcamento de {orcamento} movimento(s), alcanca {len(alcancaveis)} posicoes:")
    print(", ".join(alcancaveis))
    fora = sorted(
        (vertice for vertice, distancia in distancias.items() if distancia > orcamento),
        key=str,
    )
    print("Nao alcancaveis dentro do orcamento:", ", ".join(fora) if fora else "nenhuma")
