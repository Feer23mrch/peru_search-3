"""
Greedy Best First Search
Usa solo la heurística h(n) = distancia directa al destino.
Rápido pero no garantiza la mejor ruta.
"""

import time
import heapq
from data.grafo import heuristica


def greedy(grafo, origen, destino):
    """
    Busca una ruta usando Greedy Best First Search.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms
    """
    inicio = time.perf_counter()

    # Cola de prioridad: (h(n), nodo, camino, costo_acumulado)
    h_inicial = heuristica(origen, destino)
    cola = [(h_inicial, origen, [origen], 0.0)]
    visitados = set()
    nodos_explorados = 0

    while cola:
        h, nodo_actual, camino, costo_actual = heapq.heappop(cola)

        if nodo_actual in visitados:
            continue
        visitados.add(nodo_actual)
        nodos_explorados += 1

        if nodo_actual == destino:
            tiempo_ms = (time.perf_counter() - inicio) * 1000
            return {
                "algoritmo": "Greedy",
                "ruta": camino,
                "distancia_km": round(costo_actual, 2),
                "nodos_explorados": nodos_explorados,
                "tiempo_ms": round(tiempo_ms, 4),
                "encontrado": True,
            }

        for vecino, peso in grafo[nodo_actual].items():
            if vecino not in visitados:
                h_vecino = heuristica(vecino, destino)
                heapq.heappush(cola, (h_vecino, vecino, camino + [vecino], costo_actual + peso))

    tiempo_ms = (time.perf_counter() - inicio) * 1000
    return {
        "algoritmo": "Greedy",
        "ruta": [],
        "distancia_km": 0,
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": False,
    }
