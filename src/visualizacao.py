"""Desenha mapas direcionados com custos legiveis."""

import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from src.grafo import Grafo


CORES_TERRENO = {
    "grama": "#8fcf8a",
    "terra": "#edc66f",
    "pedra": "#c5d0dc",
}
COR_ARCO = "#58677d"
COR_MAO_UNICA = "#d05a36"


def desenhar_grafo(grafo: Grafo, titulo: str = "Mapa direcionado") -> None:
    """Desenha vertices, passagens direcionadas, custos e celulas vazias."""
    rede = nx.DiGraph()
    for vertice, atributos in grafo.vertices.items():
        rede.add_node(vertice, **atributos)
    for origem, vizinhos in grafo.adjacencia.items():
        for destino, custo in vizinhos:
            rede.add_edge(origem, destino, weight=custo)

    posicoes = {
        vertice: (atributos["coluna"], -atributos["linha"])
        for vertice, atributos in grafo.vertices.items()
    }
    cores_nos = [
        CORES_TERRENO.get(grafo.vertices[v].get("terreno"), "#8fcf8a")
        for v in rede.nodes
    ]

    pares = set(rede.edges)
    bidirecionais = [
        (u, v) for u, v in rede.edges if (v, u) in pares
    ]
    mao_unica = [
        (u, v) for u, v in rede.edges if (v, u) not in pares
    ]

    figura, eixo = plt.subplots(figsize=(11, 8), constrained_layout=True)
    nx.draw_networkx_nodes(
        rede, posicoes, node_color=cores_nos, node_size=1150,
        edgecolors="#344054", linewidths=1.5, ax=eixo,
    )
    nx.draw_networkx_labels(
        rede, posicoes, font_size=10, font_weight="bold", ax=eixo,
    )

    # Em arcos recíprocos, a mesma curvatura os coloca em lados opostos da linha.
    if bidirecionais:
        nx.draw_networkx_edges(
            rede, posicoes, edgelist=bidirecionais,
            edge_color=COR_ARCO, width=1.7, arrows=True,
            arrowstyle="-|>", arrowsize=17,
            connectionstyle="arc3,rad=0.24",
            min_source_margin=18, min_target_margin=20, ax=eixo,
        )
    if mao_unica:
        nx.draw_networkx_edges(
            rede, posicoes, edgelist=mao_unica,
            edge_color=COR_MAO_UNICA, width=2.6, style="dashed", arrows=True,
            arrowstyle="-|>", arrowsize=19,
            connectionstyle="arc3,rad=0.0",
            min_source_margin=18, min_target_margin=20, ax=eixo,
        )

    rotulos_pares = {
        (u, v): str(dados["weight"])
        for u, v, dados in rede.edges(data=True)
        if (v, u) in pares
    }
    rotulos_unicos = {
        (u, v): str(dados["weight"])
        for u, v, dados in rede.edges(data=True)
        if (v, u) not in pares
    }
    if rotulos_pares:
        nx.draw_networkx_edge_labels(
            rede, posicoes, edge_labels=rotulos_pares,
            font_size=9, font_color="#344054", rotate=False,
            label_pos=0.5,
            bbox={"facecolor": "white", "alpha": 0.88, "pad": 0.8, "edgecolor": "none"},
            connectionstyle="arc3,rad=0.24", ax=eixo,
        )
    if rotulos_unicos:
        nx.draw_networkx_edge_labels(
            rede, posicoes, edge_labels=rotulos_unicos,
            font_size=9, font_color=COR_MAO_UNICA, font_weight="bold",
            rotate=False, label_pos=0.52,
            bbox={"facecolor": "white", "alpha": 0.92, "pad": 1.0, "edgecolor": "none"},
            ax=eixo,
        )

    linhas = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
    colunas = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
    ocupadas = {
        (a["linha"], a["coluna"])
        for a in grafo.vertices.values()
        if "linha" in a and "coluna" in a
    }
    tem_obstaculo = False
    if linhas and colunas:
        for linha in range(min(linhas), max(linhas) + 1):
            for coluna in range(min(colunas), max(colunas) + 1):
                if (linha, coluna) not in ocupadas:
                    tem_obstaculo = True
                    eixo.scatter(
                        coluna, -linha, marker="s", s=1100,
                        facecolor="#f1f3f7", edgecolor="#7b8798",
                        linewidth=1.5, hatch="///", zorder=1,
                    )
                    eixo.text(
                        coluna, -linha, "OBSTACULO", ha="center", va="center",
                        fontsize=7.5, fontweight="bold", color="#58677d", zorder=2,
                    )

    terrenos = sorted({a.get("terreno") for a in grafo.vertices.values()} - {None})
    legenda = [
        Patch(facecolor=CORES_TERRENO.get(t, "#8fcf8a"), label=t.title())
        for t in terrenos
    ]
    if tem_obstaculo:
        legenda.append(Patch(
            facecolor="#f1f3f7", edgecolor="#7b8798", hatch="///", label="Obstaculo"
        ))
    if bidirecionais:
        legenda.append(Line2D(
            [0], [0], color=COR_ARCO, marker=">", linewidth=1.7,
            label="Passagem nos dois sentidos",
        ))
    if mao_unica:
        legenda.append(Line2D(
            [0], [0], color=COR_MAO_UNICA, marker=">", linestyle="--",
            linewidth=2.4, label="Passagem de mao unica",
        ))

    eixo.set_title(titulo, fontsize=16, fontweight="bold", pad=18)
    eixo.set_aspect("equal")
    eixo.set_xticks([])
    eixo.set_yticks([])
    eixo.margins(0.25)
    for lado in eixo.spines.values():
        lado.set_visible(False)
    eixo.legend(handles=legenda, loc="upper left", bbox_to_anchor=(1.02, 1),
                frameon=True, fontsize=10)

    plt.show()
    plt.close(figura)



def desenhar_caminho(
    grafo: Grafo,
    caminho: list[str],
    algoritmo: str,
) -> None:
    """Desenha somente os vertices e arcos da rota encontrada."""
    if not caminho:
        raise ValueError("O caminho precisa conter ao menos um vertice.")

    rede = nx.DiGraph()
    for vertice in caminho:
        rede.add_node(vertice, **grafo.vertices[vertice])
    for origem, destino in zip(caminho, caminho[1:]):
        custo = next(
            peso for vizinho, peso in grafo.adjacencia[origem]
            if vizinho == destino
        )
        rede.add_edge(origem, destino, weight=custo)

    posicoes = {
        vertice: (atributos["coluna"], -atributos["linha"])
        for vertice, atributos in rede.nodes(data=True)
    }
    cores = [
        CORES_TERRENO.get(rede.nodes[v].get("terreno"), "#8fcf8a")
        for v in rede.nodes
    ]

    figura, eixo = plt.subplots(figsize=(10, 7), constrained_layout=True)
    nx.draw_networkx_nodes(
        rede, posicoes, node_color=cores, node_size=1150,
        edgecolors="#344054", linewidths=1.5, ax=eixo,
    )
    nx.draw_networkx_labels(
        rede, posicoes, font_size=10, font_weight="bold", ax=eixo,
    )
    if rede.number_of_edges():
        nx.draw_networkx_edges(
            rede, posicoes, edge_color=COR_ARCO, width=2.4,
            arrows=True, arrowstyle="-|>", arrowsize=20,
            min_source_margin=18, min_target_margin=20, ax=eixo,
        )
        nx.draw_networkx_edge_labels(
            rede, posicoes,
            edge_labels={(u, v): str(dados["weight"])
                         for u, v, dados in rede.edges(data=True)},
            font_size=10, font_color="#344054", rotate=False,
            bbox={"facecolor": "white", "alpha": 0.9, "pad": 0.8, "edgecolor": "none"},
            ax=eixo,
        )

    terrenos = sorted({rede.nodes[v].get("terreno") for v in rede.nodes} - {None})
    legenda = [
        Patch(facecolor=CORES_TERRENO.get(t, "#8fcf8a"), label=t.title())
        for t in terrenos
    ]
    if rede.number_of_edges():
        legenda.append(Line2D(
            [0], [0], color=COR_ARCO, marker=">", linewidth=2.4,
            label="Movimento da rota",
        ))
    eixo.set_title(f"Caminho encontrado por {algoritmo}", fontsize=15, fontweight="bold")
    linhas_mapa = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
    colunas_mapa = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
    if linhas_mapa and colunas_mapa:
        eixo.set_xlim(min(colunas_mapa) - 0.5, max(colunas_mapa) + 0.5)
        eixo.set_ylim(-max(linhas_mapa) - 0.5, -min(linhas_mapa) + 0.5)

    eixo.set_aspect("equal")
    eixo.set_xticks([])
    eixo.set_yticks([])
    for lado in eixo.spines.values():
        lado.set_visible(False)
    if legenda:
        eixo.legend(handles=legenda, loc="upper left", bbox_to_anchor=(1.02, 1))

    plt.show()
    plt.close(figura)


def desenhar_comparacao_rotas(
    grafo: Grafo,
    rotas: list[tuple[str, list[str]]],
) -> None:
    """Mostra varias rotas lado a lado na mesma janela, sem salvar imagens."""
    if not rotas or any(not caminho for _, caminho in rotas):
        raise ValueError("Cada algoritmo precisa ter uma rota para a comparacao visual.")

    quantidade = len(rotas)
    figura, grade_eixos = plt.subplots(
        1, quantidade, figsize=(6.5 * quantidade, 7), squeeze=False,
    )
    figura.suptitle("Comparacao dos caminhos encontrados", fontsize=17, fontweight="bold")

    linhas_mapa = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
    colunas_mapa = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
    terrenos = sorted({
        grafo.vertices[vertice].get("terreno")
        for _, caminho in rotas
        for vertice in caminho
    } - {None})
    legenda = [
        Patch(facecolor=CORES_TERRENO.get(terreno, "#8fcf8a"), label=terreno.title())
        for terreno in terrenos
    ]
    legenda.append(Line2D(
        [0], [0], color=COR_ARCO, marker=">", linewidth=2.4,
        label="Movimento da rota",
    ))

    for eixo, (algoritmo, caminho) in zip(grade_eixos[0], rotas):
        rede = nx.DiGraph()
        for vertice in caminho:
            rede.add_node(vertice, **grafo.vertices[vertice])
        for origem, destino in zip(caminho, caminho[1:]):
            custo = next(
                peso for vizinho, peso in grafo.adjacencia[origem]
                if vizinho == destino
            )
            rede.add_edge(origem, destino, weight=custo)

        posicoes = {
            vertice: (atributos["coluna"], -atributos["linha"])
            for vertice, atributos in rede.nodes(data=True)
        }
        cores = [
            CORES_TERRENO.get(rede.nodes[vertice].get("terreno"), "#8fcf8a")
            for vertice in rede.nodes
        ]
        nx.draw_networkx_nodes(
            rede, posicoes, node_color=cores, node_size=1050,
            edgecolors="#344054", linewidths=1.5, ax=eixo,
        )
        nx.draw_networkx_labels(
            rede, posicoes, font_size=9, font_weight="bold", ax=eixo,
        )
        if rede.number_of_edges():
            nx.draw_networkx_edges(
                rede, posicoes, edge_color=COR_ARCO, width=2.2,
                arrows=True, arrowstyle="-|>", arrowsize=18,
                min_source_margin=18, min_target_margin=20, ax=eixo,
            )
            nx.draw_networkx_edge_labels(
                rede, posicoes,
                edge_labels={(u, v): str(dados["weight"])
                             for u, v, dados in rede.edges(data=True)},
                font_size=8, font_color="#344054", rotate=False,
                bbox={"facecolor": "white", "alpha": 0.9, "pad": 0.6, "edgecolor": "none"},
                ax=eixo,
            )

        movimentos = len(caminho) - 1
        custo_total = sum(dados["weight"] for _, _, dados in rede.edges(data=True))
        eixo.set_title(
            f"{algoritmo}: {movimentos} movimento(s), custo {custo_total:g}",
            fontsize=11, fontweight="bold",
        )
        if linhas_mapa and colunas_mapa:
            eixo.set_xlim(min(colunas_mapa) - 0.5, max(colunas_mapa) + 0.5)
            eixo.set_ylim(-max(linhas_mapa) - 0.5, -min(linhas_mapa) + 0.5)
        eixo.set_aspect("equal")
        eixo.set_xticks([])
        eixo.set_yticks([])
        for lado in eixo.spines.values():
            lado.set_visible(False)

    figura.legend(handles=legenda, loc="lower center", ncol=len(legenda), frameon=True)
    figura.subplots_adjust(top=0.88, bottom=0.13, wspace=0.18)
    plt.show()
    plt.close(figura)


def desenhar_comparacao_caminhos(
    grafo: Grafo,
    caminho_dfs: list[str],
    caminho_bfs: list[str],
) -> None:
    """Mostra DFS e BFS lado a lado na mesma janela."""
    desenhar_comparacao_rotas(grafo, [("DFS", caminho_dfs), ("BFS", caminho_bfs)])

def desenhar_alcance_orcamentos(
    grafo: Grafo,
    origem: str,
    orcamentos: list[int | float],
    predecessores: dict[str, str | None],
    distancias: dict[str, int | float],
) -> None:
    """Mostra lado a lado as posicoes alcancaveis por custo total."""
    valores = sorted(orcamentos)
    if not valores or origem not in grafo.vertices:
        raise ValueError("Informe orcamentos e uma origem existente.")

    figura, grade_eixos = plt.subplots(
        1, len(valores), figsize=(6.5 * len(valores), 7), squeeze=False,
    )
    figura.suptitle("Alcance por orcamento de custo total", fontsize=17, fontweight="bold")

    linhas_mapa = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
    colunas_mapa = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
    todos_alcancaveis = {
        vertice for vertice, distancia in distancias.items()
        if any(distancia <= limite for limite in valores)
    }
    terrenos = sorted({
        grafo.vertices[vertice].get("terreno") for vertice in todos_alcancaveis
    } - {None})
    legenda = [
        Patch(facecolor=CORES_TERRENO.get(terreno, "#8fcf8a"), label=terreno.title())
        for terreno in terrenos
    ]
    legenda.extend([
        Line2D([0], [0], color=COR_ARCO, marker=">", linewidth=2,
               label="Ligacao da arvore de custos minimos"),
        Line2D([0], [0], marker="o", color="white", markerfacecolor="#c5d0dc",
               markeredgecolor=COR_MAO_UNICA, markeredgewidth=2, label="Origem"),
    ])

    for eixo, orcamento in zip(grade_eixos[0], valores):
        alcancaveis = {
            vertice for vertice, distancia in distancias.items()
            if distancia <= orcamento
        }
        rede = nx.DiGraph()
        for vertice in alcancaveis:
            rede.add_node(vertice, **grafo.vertices[vertice])
        for destino in alcancaveis:
            if destino == origem:
                continue
            anterior = predecessores[destino]
            if anterior in alcancaveis:
                custo = next(
                    peso for vizinho, peso in grafo.adjacencia[anterior]
                    if vizinho == destino
                )
                rede.add_edge(anterior, destino, weight=custo)

        posicoes = {
            vertice: (atributos["coluna"], -atributos["linha"])
            for vertice, atributos in rede.nodes(data=True)
        }
        cores = [
            CORES_TERRENO.get(rede.nodes[vertice].get("terreno"), "#8fcf8a")
            for vertice in rede.nodes
        ]
        bordas = [COR_MAO_UNICA if vertice == origem else "#344054" for vertice in rede.nodes]
        nx.draw_networkx_nodes(
            rede, posicoes, node_color=cores, node_size=1050,
            edgecolors=bordas, linewidths=2, ax=eixo,
        )
        rotulos = {
            vertice: f"{vertice}\ncusto {distancias[vertice]:g}"
            for vertice in rede.nodes
        }
        nx.draw_networkx_labels(
            rede, posicoes, labels=rotulos, font_size=7.5,
            font_weight="bold", ax=eixo,
        )
        if rede.number_of_edges():
            nx.draw_networkx_edges(
                rede, posicoes, edge_color=COR_ARCO, width=1.8,
                arrows=True, arrowstyle="-|>", arrowsize=15,
                min_source_margin=18, min_target_margin=20, ax=eixo,
            )
        eixo.set_title(
            f"Orcamento {orcamento}: {len(alcancaveis)} posicoes",
            fontsize=11, fontweight="bold",
        )
        if linhas_mapa and colunas_mapa:
            eixo.set_xlim(min(colunas_mapa) - 0.5, max(colunas_mapa) + 0.5)
            eixo.set_ylim(-max(linhas_mapa) - 0.5, -min(linhas_mapa) + 0.5)
        eixo.set_aspect("equal")
        eixo.set_xticks([])
        eixo.set_yticks([])
        for lado in eixo.spines.values():
            lado.set_visible(False)

    figura.legend(handles=legenda, loc="lower center", ncol=min(len(legenda), 5), frameon=True)
    figura.subplots_adjust(top=0.88, bottom=0.13, wspace=0.18)
    plt.show()
    plt.close(figura)

def desenhar_comparacao_estados_rotas(
    casos: list[tuple[
        str, Grafo, str, str, list[str] | None, list[str] | None, tuple[str, str], bool
    ]],
) -> None:
    """Mostra mapas completos antes/depois com as rotas destacadas."""
    if not casos:
        return

    quantidade_colunas = 2
    quantidade_linhas = (len(casos) + quantidade_colunas - 1) // quantidade_colunas
    figura, grade_eixos = plt.subplots(
        quantidade_linhas,
        quantidade_colunas,
        figsize=(8.5 * quantidade_colunas, 8 * quantidade_linhas),
        squeeze=False,
    )
    figura.suptitle("Experimento 3: mapas e rotas antes/depois", fontsize=17, fontweight="bold")

    terrenos = sorted({
        atributos.get("terreno")
        for _, grafo, *_ in casos
        for atributos in grafo.vertices.values()
    } - {None})
    legenda = [
        Patch(facecolor=CORES_TERRENO.get(terreno, "#8fcf8a"), label=terreno.title())
        for terreno in terrenos
    ]
    legenda.extend([
        Patch(facecolor="#f1f3f7", edgecolor="#7b8798", hatch="///", label="Obstaculo"),
        Line2D([0], [0], color=COR_ARCO, marker=">", linewidth=1.5, label="Passagem"),
        Line2D([0], [0], color=COR_MAO_UNICA, marker=">", linestyle="--", linewidth=2.5,
               label="Passagem modificada ativa"),
        Line2D([0], [0], color="#0077b6", marker=">", linewidth=3, label="Rota BFS"),
        Line2D([0], [0], color="#7b2cbf", marker=">", linewidth=3, label="Rota Dijkstra"),
    ])

    for eixo, caso in zip(grade_eixos.flat, casos):
        rotulo, grafo, origem, destino, rota_bfs, rota_dijkstra, passagem, ativa = caso
        rede = nx.DiGraph()
        for vertice, atributos in grafo.vertices.items():
            rede.add_node(vertice, **atributos)
        for u, vizinhos in grafo.adjacencia.items():
            for v, custo in vizinhos:
                rede.add_edge(u, v, weight=custo)

        posicoes = {
            vertice: (atributos["coluna"], -atributos["linha"])
            for vertice, atributos in grafo.vertices.items()
        }
        linhas_mapa = [a["linha"] for a in grafo.vertices.values() if "linha" in a]
        colunas_mapa = [a["coluna"] for a in grafo.vertices.values() if "coluna" in a]
        ocupadas = {
            (a["linha"], a["coluna"])
            for a in grafo.vertices.values()
            if "linha" in a and "coluna" in a
        }
        if linhas_mapa and colunas_mapa:
            for linha in range(min(linhas_mapa), max(linhas_mapa) + 1):
                for coluna in range(min(colunas_mapa), max(colunas_mapa) + 1):
                    if (linha, coluna) not in ocupadas:
                        eixo.scatter(
                            coluna, -linha, marker="s", s=850,
                            facecolor="#f1f3f7", edgecolor="#7b8798",
                            linewidth=1.2, hatch="///", zorder=0,
                        )
                        eixo.text(
                            coluna, -linha, "OBST.", ha="center", va="center",
                            fontsize=6.5, fontweight="bold", color="#58677d", zorder=1,
                        )

        pares = set(rede.edges)
        bidirecionais = [(u, v) for u, v in rede.edges if (v, u) in pares]
        mao_unica = [(u, v) for u, v in rede.edges if (v, u) not in pares]
        if bidirecionais:
            nx.draw_networkx_edges(
                rede, posicoes, edgelist=bidirecionais, edge_color=COR_ARCO,
                width=1.0, alpha=0.48, arrows=True, arrowstyle="-|>", arrowsize=13,
                connectionstyle="arc3,rad=0.32", min_source_margin=21,
                min_target_margin=23, ax=eixo,
            )
        if mao_unica:
            nx.draw_networkx_edges(
                rede, posicoes, edgelist=mao_unica, edge_color=COR_MAO_UNICA,
                width=1.5, alpha=0.72, style="dashed", arrows=True, arrowstyle="-|>", arrowsize=14,
                connectionstyle="arc3,rad=0.12", min_source_margin=21,
                min_target_margin=23, ax=eixo,
            )
        nx.draw_networkx_edge_labels(
            rede, posicoes,
            edge_labels={(u, v): str(dados["weight"])
                         for u, v, dados in rede.edges(data=True)},
            font_size=6, font_color="#344054", rotate=False,
            bbox={"facecolor": "white", "alpha": 0.78, "pad": 0.3, "edgecolor": "none"},
            connectionstyle="arc3,rad=0.32", ax=eixo,
        )

        cores = [CORES_TERRENO.get(grafo.vertices[v].get("terreno"), "#8fcf8a") for v in rede.nodes]
        nx.draw_networkx_nodes(
            rede, posicoes, node_color=cores, node_size=600,
            edgecolors="#344054", linewidths=1.2, ax=eixo,
        )
        nx.draw_networkx_labels(rede, posicoes, font_size=7.5, font_weight="bold", ax=eixo)

        rotas = []
        if rota_bfs is not None and rota_bfs == rota_dijkstra:
            rotas.append((rota_bfs, "#7b2cbf", "BFS e Dijkstra"))
        else:
            if rota_bfs is not None:
                rotas.append((rota_bfs, "#0077b6", "BFS"))
            if rota_dijkstra is not None:
                rotas.append((rota_dijkstra, "#7b2cbf", "Dijkstra"))
        for rota, cor, _nome in rotas:
            arestas_rota = list(zip(rota, rota[1:]))
            if arestas_rota:
                nx.draw_networkx_edges(
                    rede, posicoes, edgelist=arestas_rota, edge_color=cor,
                    width=3.6, arrows=True, arrowstyle="-|>", arrowsize=19,
                    connectionstyle="arc3,rad=0.50", min_source_margin=22,
                    min_target_margin=24, ax=eixo,
                )
            nos_rota = list(dict.fromkeys(rota))
            nx.draw_networkx_nodes(
                rede, posicoes, nodelist=nos_rota,
                node_color=[CORES_TERRENO.get(grafo.vertices[v].get("terreno"), "#8fcf8a") for v in nos_rota],
                node_size=630, edgecolors=cor, linewidths=3.0, ax=eixo,
            )

        if ativa and passagem in rede.edges:
            nx.draw_networkx_edges(
                rede, posicoes, edgelist=[passagem], edge_color=COR_MAO_UNICA,
                width=3.4, style="dashed", arrows=True, arrowstyle="-|>", arrowsize=17,
                connectionstyle="arc3,rad=-0.42", min_source_margin=22,
                min_target_margin=24, ax=eixo,
            )
        else:
            eixo.text(
                0.5, 0.015, f"Passagem {passagem[0]} -> {passagem[1]} bloqueada",
                transform=eixo.transAxes, ha="center", va="bottom",
                fontsize=8, color=COR_MAO_UNICA, fontweight="bold",
            )

        def resumo(rota: list[str] | None) -> str:
            if rota is None:
                return "sem rota"
            custo = sum(
                next(peso for vizinho, peso in grafo.adjacencia[u] if vizinho == v)
                for u, v in zip(rota, rota[1:])
            )
            return f"{len(rota) - 1} mov., custo {custo:g}"

        eixo.set_title(
            f"{rotulo}\n{origem} -> {destino} | BFS {resumo(rota_bfs)} | Dijkstra {resumo(rota_dijkstra)}",
            fontsize=9, fontweight="bold",
        )
        if linhas_mapa and colunas_mapa:
            eixo.set_xlim(min(colunas_mapa) - 0.5, max(colunas_mapa) + 0.5)
            eixo.set_ylim(-max(linhas_mapa) - 0.5, -min(linhas_mapa) + 0.5)
        eixo.set_aspect("equal")
        eixo.set_xticks([])
        eixo.set_yticks([])
        for lado in eixo.spines.values():
            lado.set_visible(False)

    for eixo in list(grade_eixos.flat)[len(casos):]:
        eixo.set_visible(False)
    figura.legend(handles=legenda, loc="lower center", ncol=4, frameon=True, fontsize=8)
    figura.subplots_adjust(top=0.9, bottom=0.1, wspace=0.16, hspace=0.3)
    plt.show()
    plt.close(figura)
