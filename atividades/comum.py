from src.grafo import Grafo


def custo_rota(grafo: Grafo, rota: list[str]) -> float:
    total = 0
    for origem, destino in zip(rota, rota[1:]):
        total += next(custo for vizinho, custo in grafo.adjacencia[origem] if vizinho == destino)
    return total


def mostrar_rota(grafo: Grafo, rota: list[str] | None) -> None:
    if rota is None:
        print("Nao existe rota entre esses pontos seguindo o sentido das passagens.")
        return
    print("Rota:", " -> ".join(rota))
    print(f"Movimentos: {len(rota) - 1}")
    print(f"Custo da rota: {custo_rota(grafo, rota):g}")
