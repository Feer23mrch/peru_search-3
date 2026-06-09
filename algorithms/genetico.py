"""
Algoritmo Genético para encontrar rutas entre dos provincias.

Representación:
  - Individuo: lista de nodos intermedios entre origen y destino
  - Fitness: 1 / distancia_total  (mayor = mejor)
  - Operadores: selección por torneo, cruce de un punto, mutación por intercambio

El AG trabaja sobre los nodos del grafo, construyendo rutas válidas.
"""

import time
import random
from data.grafo import heuristica
from data.provincias import PROVINCIAS


def _distancia_ruta(grafo, ruta):
    """Calcula la distancia total de una ruta. Retorna inf si hay aristas inexistentes."""
    total = 0.0
    for i in range(len(ruta) - 1):
        a, b = ruta[i], ruta[i + 1]
        if b not in grafo[a]:
            return float("inf")
        total += grafo[a][b]
    return total


def _fitness(grafo, ruta):
    dist = _distancia_ruta(grafo, ruta)
    if dist == float("inf") or dist == 0:
        return 0.0
    return 1.0 / dist


def _crear_individuo(grafo, origen, destino, nodos):
    """
    Crea un individuo (ruta) usando una caminata aleatoria guiada
    hacia el destino desde el origen.
    """
    max_pasos = min(20, len(nodos))
    camino = [origen]
    visitados = {origen}

    for _ in range(max_pasos):
        actual = camino[-1]
        if actual == destino:
            break
        vecinos = [v for v in grafo[actual] if v not in visitados]
        if not vecinos:
            break
        # Con probabilidad 0.6 elegir el vecino más cercano al destino
        if random.random() < 0.6:
            vecinos.sort(key=lambda v: heuristica(v, destino))
            siguiente = vecinos[0]
        else:
            siguiente = random.choice(vecinos)
        camino.append(siguiente)
        visitados.add(siguiente)

    if camino[-1] != destino:
        camino.append(destino)

    return camino


def _seleccion_torneo(poblacion, fitnesses, k=3):
    """Selección por torneo de tamaño k."""
    candidatos = random.sample(range(len(poblacion)), min(k, len(poblacion)))
    mejor = max(candidatos, key=lambda i: fitnesses[i])
    return poblacion[mejor]


def _cruce(padre1, padre2):
    """Cruce: intenta combinar nodos comunes de ambos padres."""
    comunes = set(padre1) & set(padre2) - {padre1[0], padre1[-1]}
    if not comunes:
        return padre1[:]

    punto = random.choice(list(comunes))
    idx1 = padre1.index(punto)
    idx2 = padre2.index(punto)

    hijo = padre1[:idx1 + 1] + padre2[idx2 + 1:]
    # Eliminar duplicados manteniendo orden
    visto = set()
    resultado = []
    for n in hijo:
        if n not in visto:
            resultado.append(n)
            visto.add(n)
    return resultado


def _mutacion(grafo, individuo, tasa=0.2):
    """Mutación: reemplaza un nodo intermedio por un vecino aleatorio."""
    if len(individuo) <= 2 or random.random() > tasa:
        return individuo

    nuevo = individuo[:]
    idx = random.randint(1, len(nuevo) - 2)
    nodo = nuevo[idx]
    vecinos = list(grafo[nodo].keys())
    if vecinos:
        nuevo[idx] = random.choice(vecinos)

    # Eliminar duplicados
    visto = set()
    resultado = []
    for n in nuevo:
        if n not in visto:
            resultado.append(n)
            visto.add(n)

    if resultado[0] != individuo[0]:
        resultado.insert(0, individuo[0])
    if resultado[-1] != individuo[-1]:
        resultado.append(individuo[-1])

    return resultado


def genetico(grafo, origen, destino,
             tam_poblacion=80,
             generaciones=150,
             tasa_mutacion=0.25):
    """
    Busca una ruta usando Algoritmo Genético.

    Returns:
        dict con ruta, distancia, nodos_explorados, tiempo_ms, generaciones
    """
    inicio = time.perf_counter()
    nodos = list(PROVINCIAS.keys())
    nodos_explorados = 0

    # Inicializar población
    poblacion = []
    for _ in range(tam_poblacion):
        individuo = _crear_individuo(grafo, origen, destino, nodos)
        poblacion.append(individuo)
        nodos_explorados += len(individuo)

    mejor_ruta = None
    mejor_dist = float("inf")

    for gen in range(generaciones):
        fitnesses = [_fitness(grafo, ind) for ind in poblacion]

        # Actualizar mejor solución
        for ind, fit in zip(poblacion, fitnesses):
            if fit > 0:
                dist = 1.0 / fit
                if ind[-1] == destino and dist < mejor_dist:
                    mejor_dist = dist
                    mejor_ruta = ind[:]

        # Elitismo: conservar el mejor
        idx_mejor = max(range(len(poblacion)), key=lambda i: fitnesses[i])
        elite = poblacion[idx_mejor]

        # Nueva generación
        nueva_gen = [elite]
        while len(nueva_gen) < tam_poblacion:
            p1 = _seleccion_torneo(poblacion, fitnesses)
            p2 = _seleccion_torneo(poblacion, fitnesses)
            hijo = _cruce(p1, p2)
            hijo = _mutacion(grafo, hijo, tasa_mutacion)
            nueva_gen.append(hijo)
            nodos_explorados += len(hijo)

        poblacion = nueva_gen

    tiempo_ms = (time.perf_counter() - inicio) * 1000

    if mejor_ruta is None or mejor_dist == float("inf"):
        mejor_ruta = None
        mejor_dist = 0

    if mejor_ruta:
        return {
            "algoritmo": "Genético",
            "ruta": mejor_ruta,
            "distancia_km": round(mejor_dist, 2),
            "nodos_explorados": nodos_explorados,
            "tiempo_ms": round(tiempo_ms, 4),
            "generaciones": generaciones,
            "encontrado": True,
        }
    return {
        "algoritmo": "Genético",
        "ruta": [],
        "distancia_km": 0,
        "nodos_explorados": nodos_explorados,
        "tiempo_ms": round(tiempo_ms, 4),
        "encontrado": False,
    }
