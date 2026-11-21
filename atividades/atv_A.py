"""Exploracao e alcancabilidade com DFS."""
from src.grafo import Grafo
from src.algoritmos.dfs import dfs, caminho_dfs
from atividades.comum import mostrar_rota


def executar(grafo: Grafo, origem: str, destino: str) -> None:
    _, alcancaveis = dfs(grafo, origem)
    print("Posicoes alcancaveis por DFS:", ", ".join(sorted(alcancaveis)))
    rota = caminho_dfs(grafo, origem, destino)
    print(f"Destino {destino}: {'alcancavel' if rota is not None else 'inalcancavel'}")
    mostrar_rota(grafo, rota)
    if rota is None:
        return
    try:
        from src.visualizacao import desenhar_caminho
        desenhar_caminho(grafo, rota, "DFS")
    except ModuleNotFoundError as erro:
        if erro.name in {"networkx", "matplotlib"}:
            print("Para desenhar a rota, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
        else:
            raise
