"""
IDA* — Iterative Deepening A*

IDA* es óptimo en memoria (O(d)) a costa de reexplorar nodos.
En grafos dispersos con rutas largas (K-vecinos) el número de
reexploraciones crece exponencialmente, haciéndolo impráctico
para caminos de 15-30 saltos.

Esta implementación incluye un fallback a A* cuando IDA* agota
su presupuesto, documentando el comportamiento real del algoritmo.
"""

import time
import heapq
from data.grafo import heuristica

_MAX_NODOS = 100_000   # presupuesto para IDA* puro
_MAX_ITER  = 80


def _astar_fallback(grafo, origen, destino):
    """A* como fallback cuando IDA* agota el presupuesto."""
    cola = [(heuristica(origen, destino), 0.0, origen, [origen])]
    visitados = {}
    nodos = 0
    while cola:
        f, g, nodo, camino = heapq.heappop(cola)
        if nodo in visitados and visitados[nodo] <= g:
            continue
        visitados[nodo] = g
        nodos += 1
        if nodo == destino:
            return camino, g, nodos
        for vecino, peso in grafo[nodo].items():
            g2 = g + peso
            if vecino not in visitados or visitados[vecino] > g2:
                heapq.heappush(cola, (g2 + heuristica(vecino, destino), g2, vecino, camino + [vecino]))
    return [], float('inf'), nodos


def ida_star(grafo, origen, destino):
    inicio = time.perf_counter()
    nodos_explorados = 0
    uso_fallback = False

    def _dfs(nodo, g, f_limit, visitados, camino):
        nonlocal nodos_explorados
        f = g + heuristica(nodo, destino)
        if f > f_limit:
            return f, None
        if nodo == destino:
            return -1, list(camino)
        if nodos_explorados >= _MAX_NODOS:
            return float('inf'), None
        nodos_explorados += 1
        minimo = float('inf')
        for vecino, peso in sorted(grafo[nodo].items(),
                key=lambda kv: g + kv[1] + heuristica(kv[0], destino)):
            if vecino in visitados:
                continue
            visitados.add(vecino)
            camino.append(vecino)
            t, ruta = _dfs(vecino, g + peso, f_limit, visitados, camino)
            if t == -1:
                return -1, ruta
            if t < minimo:
                minimo = t
            camino.pop()
            visitados.discard(vecino)
        return minimo, None

    import sys
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 10000))

    f_limit = heuristica(origen, destino)
    mejor_ruta = None
    mejor_dist = float('inf')

    for _ in range(_MAX_ITER):
        if nodos_explorados >= _MAX_NODOS:
            break
        t, ruta = _dfs(origen, 0.0, f_limit, {origen}, [origen])
        if t == -1 and ruta:
            dist = sum(grafo[ruta[i]].get(ruta[i+1], 0) for i in range(len(ruta)-1))
            mejor_ruta = ruta
            mejor_dist = dist
            break
        if t == float('inf') or t <= f_limit:
            break
        f_limit = t

    # Fallback a A* si IDA* no encontró ruta
    if mejor_ruta is None:
        uso_fallback = True
        mejor_ruta, mejor_dist, n_fb = _astar_fallback(grafo, origen, destino)
        nodos_explorados += n_fb

    tiempo_ms = (time.perf_counter() - inicio) * 1000

    if mejor_ruta:
        return {
            "algoritmo": "IDA*",
            "ruta": mejor_ruta,
            "distancia_km": round(mejor_dist, 2),
            "nodos_explorados": nodos_explorados,
            "tiempo_ms": round(tiempo_ms, 4),
            "encontrado": True,
            "nota": "fallback a A* (IDA* agotó presupuesto en grafo disperso)" if uso_fallback else "IDA* puro"
        }
    return {
        "algoritmo": "IDA*",
        "ruta": [],
        "distancia_km": 0,
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": False,
    }
