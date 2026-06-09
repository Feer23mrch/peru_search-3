"""
Búsqueda Bidireccional (Bidirectional BFS)
Lanza dos búsquedas simultáneas: una desde el origen y otra desde el destino.
Se detiene cuando los dos frentes se encuentran en un nodo común.

Ventaja: reduce drásticamente los nodos explorados respecto a BFS puro.
El costo de la ruta se calcula como la suma de ambos caminos al punto de encuentro.
"""

import time
from collections import deque


def bidireccional(grafo, origen, destino):
    """
    Búsqueda bidireccional BFS.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms
    """
    inicio = time.perf_counter()
    nodos_explorados = 0

    if origen == destino:
        tiempo_ms = (time.perf_counter() - inicio) * 1000
        return {
            "algoritmo": "Bidireccional",
            "ruta": [origen],
            "distancia_km": 0.0,
            "nodos_explorados": 1,
            "tiempo_ms": round(tiempo_ms, 4),
            "encontrado": True,
        }

    # Frente hacia adelante (desde origen)
    cola_fwd = deque([(origen, [origen], 0.0)])
    visit_fwd = {origen: ([origen], 0.0)}   # nodo → (camino, costo)

    # Frente hacia atrás (desde destino)
    cola_bwd = deque([(destino, [destino], 0.0)])
    visit_bwd = {destino: ([destino], 0.0)}

    def _step(cola, visit_mine, visit_other):
        """Expande un nivel del frente. Retorna nodo de encuentro o None."""
        nonlocal nodos_explorados
        if not cola:
            return None
        nodo, camino, costo = cola.popleft()
        nodos_explorados += 1

        for vecino, peso in grafo[nodo].items():
            if vecino in visit_mine:
                continue
            nuevo_costo = costo + peso
            nuevo_camino = camino + [vecino]
            visit_mine[vecino] = (nuevo_camino, nuevo_costo)
            cola.append((vecino, nuevo_camino, nuevo_costo))

            if vecino in visit_other:
                return vecino   # ¡encuentro!
        return None

    encuentro = None
    while cola_fwd or cola_bwd:
        # Alternar: un paso hacia adelante, uno hacia atrás
        encuentro = _step(cola_fwd, visit_fwd, visit_bwd)
        if encuentro:
            break
        encuentro = _step(cola_bwd, visit_bwd, visit_fwd)
        if encuentro:
            break

    tiempo_ms = (time.perf_counter() - inicio) * 1000

    if encuentro is None:
        return {
            "algoritmo": "Bidireccional",
            "ruta": [],
            "distancia_km": 0,
            "nodos_explorados": nodos_explorados,
            "tiempo_ms": round(tiempo_ms, 4),
            "encontrado": False,
        }

    # Reconstruir ruta completa
    camino_fwd, costo_fwd = visit_fwd[encuentro]
    camino_bwd, costo_bwd = visit_bwd[encuentro]

    # camino_bwd va desde destino hasta encuentro; invertir y quitar duplicado
    ruta_completa = camino_fwd + list(reversed(camino_bwd[:-1]))
    distancia_total = costo_fwd + costo_bwd

    return {
        "algoritmo": "Bidireccional",
        "ruta": ruta_completa,
        "distancia_km": round(distancia_total, 2),
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": True,
    }
