"""Compara o alcance para tres orcamentos distintos de movimentos."""
from src.grafo import Grafo
from src.algoritmos.bfs import bfs


def executar(grafo: Grafo, origem: str, orcamentos: list[int]) -> None:
    if len(orcamentos) != 3 or len(set(orcamentos)) != 3:
        raise ValueError("Informe exatamente tres orcamentos distintos.")
    if any(isinstance(valor, bool) or not isinstance(valor, int) or valor < 0 for valor in orcamentos):
        raise ValueError("Os orcamentos devem ser inteiros nao negativos.")

    predecessores, distancias = bfs(grafo, origem)
    anteriores: set[str] = set()
    print(f"Alcance a partir de {origem}, no mesmo mapa, por numero de movimentos:")
    for orcamento in sorted(orcamentos):
        alcancaveis = {
            vertice for vertice, distancia in distancias.items()
            if distancia <= orcamento
        }
        novas = sorted(alcancaveis - anteriores, key=str)
        print(f"\nOrcamento {orcamento}: {len(alcancaveis)} posicoes alcancaveis")
        print(", ".join(sorted(alcancaveis, key=str)))
        if anteriores:
            print(f"Novas posicoes desde o orcamento anterior: {', '.join(novas) if novas else 'nenhuma'}")
        anteriores = alcancaveis

    try:
        from src.visualizacao import desenhar_alcance_orcamentos
        desenhar_alcance_orcamentos(grafo, origem, sorted(orcamentos), predecessores, distancias)
    except ModuleNotFoundError as erro:
        if erro.name in {"networkx", "matplotlib"}:
            print("Para exibir os alcances, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
        else:
            raise
