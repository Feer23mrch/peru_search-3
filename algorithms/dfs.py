"""
DFS - Depth First Search
Búsqueda en profundidad. No garantiza la ruta más corta.
"""

import time


def dfs(grafo, origen, destino):
    """
    Busca una ruta de origen a destino usando DFS.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms
    """
    inicio = time.perf_counter()

    pila = [(origen, [origen], 0.0)]
    visitados = set()
    nodos_explorados = 0

    while pila:
        nodo_actual, camino, costo_actual = pila.pop()

        if nodo_actual in visitados:
            continue
        visitados.add(nodo_actual)
        nodos_explorados += 1

        if nodo_actual == destino:
            tiempo_ms = (time.perf_counter() - inicio) * 1000
            return {
                "algoritmo": "DFS",
                "ruta": camino,
                "distancia_km": round(costo_actual, 2),
                "nodos_explorados": nodos_explorados,
                "tiempo_ms": round(tiempo_ms, 4),
                "encontrado": True,
            }

        for vecino, peso in grafo[nodo_actual].items():
            if vecino not in visitados:
                pila.append((vecino, camino + [vecino], costo_actual + peso))

    tiempo_ms = (time.perf_counter() - inicio) * 1000
    return {
        "algoritmo": "DFS",
        "ruta": [],
        "distancia_km": 0,
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": False,
    }
