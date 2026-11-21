"""Menu principal do projeto de algoritmos em grafos."""
from pathlib import Path

from src.grafo import Grafo
from src.algoritmos.dfs import dfs, caminho_dfs
from src.algoritmos.bfs import bfs, caminho_bfs
from src.algoritmos.dijkstra import dijkstra, caminho_dijkstra
from atividades import atv_A, atv_B, atv_C, atv_D
from experimentos import exp_1, exp_2, exp_3


PASTA_PROJETO = Path(__file__).resolve().parent
MAPAS = {
    "1": ("Mapa padrao", PASTA_PROJETO / "data" / "mapa_padrao.json"),
    "2": ("Mapa com bloqueios", PASTA_PROJETO / "data" / "mapa_bloqueios.json"),
}
ATIVIDADES = {
    "1": ("A - Exploracao e alcancabilidade", atv_A),
    "2": ("B - Menor numero de movimentos (BFS)", atv_B),
    "3": ("C - Menor custo total (Dijkstra)", atv_C),
    "4": ("D - Alcance com orcamento de movimentos", atv_D),
}
EXPERIMENTOS = {
    "1": ("1 - DFS, BFS, Dijkstra e destino inalcançavel", exp_1),
    "2": ("2 - Alcance com dois orcamentos", exp_2),
    "3": ("3 - Bloqueio e liberacao de passagens", exp_3),
}


def escolher(titulo: str, opcoes: dict[str, tuple]) -> str | None:
    while True:
        print(f"\n{titulo}")
        for chave, item in opcoes.items():
            print(f"  {chave}. {item[0]}")
        print("  0. Voltar")
        valor = input("> ").strip()
        if valor == "0":
            return None
        if valor in opcoes:
            return valor
        print("Opcao invalida. Escolha uma das opcoes exibidas.")


def selecionar_mapa() -> tuple[str, Grafo] | None:
    opcoes = {k: (nome, caminho) for k, (nome, caminho) in MAPAS.items()}
    escolha = escolher("Selecione o mapa:", opcoes)
    if escolha is None:
        return None
    nome, caminho = MAPAS[escolha]
    return nome, Grafo.de_json(caminho)


def mostrar_vertices(grafo: Grafo) -> None:
    print("\nVértices:")
    print(", ".join(map(str, grafo.vertices)))


def ler_vertice(grafo: Grafo, texto: str, padrao: str | None = None) -> str | None:
    while True:
        sufixo = f" [{padrao}]" if padrao is not None else ""
        valor = input(f"{texto}{sufixo}: ").strip()
        if valor == "0":
            return None
        if not valor and padrao in grafo.vertices:
            return padrao
        if valor in grafo.vertices:
            return valor
        print("Vértice inválido. Digite um dos vértices listados ou 0 para voltar.")


def selecionar_origem(grafo: Grafo) -> str | None:
    mostrar_vertices(grafo)
    return ler_vertice(grafo, "Início (0 para voltar)")


def selecionar_pontos(
    grafo: Grafo,
    inicio_padrao: str | None = None,
    fim_padrao: str | None = None,
) -> tuple[str, str] | None:
    mostrar_vertices(grafo)
    inicio = ler_vertice(grafo, "Início (0 para voltar)", inicio_padrao)
    if inicio is None:
        return None
    fim = ler_vertice(grafo, "Fim (0 para voltar)", fim_padrao)
    if fim is None:
        return None
    return inicio, fim

def ler_inteiro(texto: str, padrao: int | None = None) -> int | None:
    while True:
        sufixo = f" [{padrao}]" if padrao is not None else ""
        valor = input(f"{texto}{sufixo} (x para voltar): ").strip()
        if valor.lower() == "x":
            return None
        if not valor and padrao is not None:
            return padrao
        try:
            numero = int(valor)
            if numero >= 0:
                return numero
        except ValueError:
            pass
        print("Digite um inteiro maior ou igual a zero, ou x para voltar.")


def custo_rota(grafo: Grafo, rota: list[str]) -> float:
    return sum(
        next(custo for vizinho, custo in grafo.adjacencia[u] if vizinho == v)
        for u, v in zip(rota, rota[1:])
    )


def mostrar_rota(grafo: Grafo, rota: list[str] | None) -> None:
    if rota is None:
        print("Nao existe rota entre esses pontos seguindo o sentido das passagens.")
        return
    print("Rota:", " -> ".join(rota))
    print(f"Movimentos: {len(rota) - 1}")
    print(f"Custo da rota: {custo_rota(grafo, rota):g}")


def pausar(texto: str) -> None:
    input(f"\nPressione Enter para voltar ao {texto} (0 tambem volta)...")


def desenhar(grafo: Grafo, nome: str) -> None:
    try:
        from src.visualizacao import desenhar_grafo
        desenhar_grafo(grafo, titulo=nome)
    except ModuleNotFoundError as erro:
        if erro.name in {"networkx", "matplotlib"}:
            print("Para desenhar, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
        else:
            raise


def desenhar_rota(grafo: Grafo, rota: list[str] | None, algoritmo: str) -> None:
    if rota is None:
        print("Imagem do caminho nao gerada porque nao existe rota.")
        return
    try:
        from src.visualizacao import desenhar_caminho
        desenhar_caminho(grafo, rota, algoritmo)
    except ModuleNotFoundError as erro:
        if erro.name in {"networkx", "matplotlib"}:
            print("Para gerar a imagem, instale NetworkX e Matplotlib no Python usado para iniciar o programa.")
        else:
            raise

def executar_algoritmo(grafo: Grafo, escolha: str, origem: str, destino: str) -> None:
    if escolha == "1":
        print("\n--- DFS: alcancabilidade e rota encontrada ---")
        _, alcancaveis = dfs(grafo, origem)
        print("Alcancaveis:", ", ".join(sorted(alcancaveis)))
        rota = caminho_dfs(grafo, origem, destino)
        mostrar_rota(grafo, rota)
        desenhar_rota(grafo, rota, "DFS")
    if escolha == "2":
        print("\n--- BFS: menor numero de movimentos ---")
        _, distancias = bfs(grafo, origem)
        rota = caminho_bfs(grafo, origem, destino)
        mostrar_rota(grafo, rota)
        if rota is not None:
            print(f"Menor numero de movimentos: {distancias[destino]:g}")
        desenhar_rota(grafo, rota, "BFS")
    if escolha == "3":
        print("\n--- Dijkstra: menor custo total ---")
        _, distancias = dijkstra(grafo, origem)
        rota, custo = caminho_dijkstra(grafo, origem, destino)
        mostrar_rota(grafo, rota)
        if rota is not None:
            print(f"Custo minimo: {custo:g}")
        inalcancaveis = [v for v, d in distancias.items() if d == float("inf")]
        if inalcancaveis:
            print("Inalcancaveis pela origem:", ", ".join(map(str, inalcancaveis)))
        desenhar_rota(grafo, rota, "Dijkstra")

def menu_navegacao() -> None:
    while True:
        selecionado = selecionar_mapa()
        if selecionado is None:
            return
        nome, grafo = selecionado
        print(f"\n{nome}: {grafo.ordem} posicoes e {grafo.tamanho} passagens direcionadas.")
        opcoes = {
            "1": ("Desenhar este mapa (depois volta ao menu inicial)", None),
            "2": ("Executar algoritmos", None),
        }
        acao = escolher("O que deseja fazer?", opcoes)
        if acao is None:
            continue
        if acao == "1":
            desenhar(grafo, nome)
            return
        while True:
            algoritmos = {
                "1": ("DFS", None), "2": ("BFS", None),
                "3": ("Dijkstra", None),
            }
            algoritmo = escolher("Selecione o algoritmo:", algoritmos)
            if algoritmo is None:
                break
            pontos = selecionar_pontos(grafo)
            if pontos is None:
                continue
            inicio, fim = pontos
            executar_algoritmo(grafo, algoritmo, inicio, fim)
            pausar("menu de algoritmos")


def menu_atividades() -> None:
    while True:
        escolha = escolher("Atividades obrigatorias:", ATIVIDADES)
        if escolha is None:
            return
        modulo = ATIVIDADES[escolha][1]
        selecionado = selecionar_mapa()
        if selecionado is None:
            continue
        nome, grafo = selecionado
        print(f"\nExecutando {ATIVIDADES[escolha][0]} no {nome}.")
        if escolha == "4":
            origem = selecionar_origem(grafo)
            if origem is None:
                continue
            orcamento = ler_inteiro("Orcamento de movimentos", 4)
            if orcamento is None:
                continue
            modulo.executar(grafo, origem, orcamento)
        else:
            pontos = selecionar_pontos(grafo)
            if pontos is None:
                continue
            inicio, fim = pontos
            modulo.executar(grafo, inicio, fim)
        pausar("menu de atividades")


def menu_experimentos() -> None:
    while True:
        escolha = escolher("Experimentos minimos:", EXPERIMENTOS)
        if escolha is None:
            return
        modulo = EXPERIMENTOS[escolha][1]
        if escolha == "1":
            mapa_padrao = Grafo.de_json(MAPAS["1"][1])
            mapa_bloqueado = Grafo.de_json(MAPAS["2"][1])
            modulo.executar(mapa_padrao, mapa_bloqueado)
        elif escolha == "2":
            selecionado = selecionar_mapa()
            if selecionado is None:
                continue
            nome, grafo = selecionado
            print(f"Experimento no {nome}.")
            origem = selecionar_origem(grafo)
            if origem is None:
                continue
            orcamentos = []
            cancelado = False
            for titulo, padrao in (("Primeiro", 2), ("Segundo", 4), ("Terceiro", 6)):
                while True:
                    orcamento = ler_inteiro(f"{titulo} orcamento", padrao)
                    if orcamento is None:
                        cancelado = True
                        break
                    if orcamento in orcamentos:
                        print("Escolha um orcamento diferente dos anteriores.")
                        continue
                    orcamentos.append(orcamento)
                    break
                if cancelado:
                    break
            if cancelado:
                continue
            modulo.executar(grafo, origem, orcamentos)
        else:
            mapa_padrao = Grafo.de_json(MAPAS["1"][1])
            mapa_bloqueado = Grafo.de_json(MAPAS["2"][1])
            modulo.executar(mapa_padrao, mapa_bloqueado)
        pausar("menu de experimentos")


def menu_principal() -> None:
    opcoes = {
        "1": ("Escolher mapa e executar algoritmos", None),
        "2": ("Atividades", None),
        "3": ("Experimentos minimos", None),
        "4": ("Desenhar um mapa", None),
    }
    while True:
        escolha = escolher("=== Exploracao e navegacao em mapas ===", opcoes)
        if escolha is None:
            print("\nPrograma encerrado.")
            return
        if escolha == "1":
            menu_navegacao()
        elif escolha == "2":
            menu_atividades()
        elif escolha == "3":
            menu_experimentos()
        else:
            selecionado = selecionar_mapa()
            if selecionado is not None:
                nome, grafo = selecionado
                desenhar(grafo, nome)
                # Ao fechar o desenho, retoma diretamente o menu principal.


if __name__ == "__main__":
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\nExecucao encerrada.")





