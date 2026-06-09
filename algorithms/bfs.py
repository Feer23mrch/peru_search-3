"""
BFS - Breadth First Search
Búsqueda en anchura. Garantiza el menor número de saltos, no la menor distancia.
"""

import time
from collections import deque


def bfs(grafo, origen, destino):
    """
    Busca una ruta de origen a destino usando BFS.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms
    """
    inicio = time.perf_counter()

    cola = deque([(origen, [origen], 0.0)])
    visitados = set([origen])
    nodos_explorados = 0

    while cola:
        nodo_actual, camino, costo_actual = cola.popleft()
        nodos_explorados += 1

        if nodo_actual == destino:
            tiempo_ms = (time.perf_counter() - inicio) * 1000
            return {
                "algoritmo": "BFS",
                "ruta": camino,
                "distancia_km": round(costo_actual, 2),
                "nodos_explorados": nodos_explorados,
                "tiempo_ms": round(tiempo_ms, 4),
                "encontrado": True,
            }

        for vecino, peso in grafo[nodo_actual].items():
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append((vecino, camino + [vecino], costo_actual + peso))

    tiempo_ms = (time.perf_counter() - inicio) * 1000
    return {
        "algoritmo": "BFS",
        "ruta": [],
        "distancia_km": 0,
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": False,
    }
