"""
Construcción del grafo geográfico del Perú.
Usa distancia Haversine entre provincias.
Soporta grafo completo o K-vecinos.
"""

from math import radians, sin, cos, sqrt, atan2
from data.provincias import PROVINCIAS


def haversine(lat1, lon1, lat2, lon2):
    """Calcula la distancia en km entre dos coordenadas GPS."""
    R = 6371
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c


def construir_grafo(k_vecinos=None):
    """
    Construye el grafo de provincias.

    Args:
        k_vecinos: Si es None, grafo completo.
                   Si es un entero, conecta solo los K vecinos más cercanos.

    Returns:
        dict: { provincia: { vecino: distancia_km, ... }, ... }
    """
    nodos = list(PROVINCIAS.keys())
    grafo = {nodo: {} for nodo in nodos}

    if k_vecinos is None:
        # Grafo completo: todas las provincias conectadas entre sí
        for i, p1 in enumerate(nodos):
            for p2 in nodos[i + 1:]:
                lat1, lon1 = PROVINCIAS[p1]
                lat2, lon2 = PROVINCIAS[p2]
                dist = haversine(lat1, lon1, lat2, lon2)
                grafo[p1][p2] = dist
                grafo[p2][p1] = dist
    else:
        # K vecinos más cercanos
        for p1 in nodos:
            lat1, lon1 = PROVINCIAS[p1]
            distancias = []
            for p2 in nodos:
                if p1 == p2:
                    continue
                lat2, lon2 = PROVINCIAS[p2]
                dist = haversine(lat1, lon1, lat2, lon2)
                distancias.append((dist, p2))
            distancias.sort()
            for dist, p2 in distancias[:k_vecinos]:
                grafo[p1][p2] = dist
                grafo[p2][p1] = dist

    return grafo


def heuristica(provincia, objetivo):
    """Distancia Haversine directa como heurística para A* y Greedy."""
    lat1, lon1 = PROVINCIAS[provincia]
    lat2, lon2 = PROVINCIAS[objetivo]
    return haversine(lat1, lon1, lat2, lon2)


def obtener_coordenadas():
    """Retorna todas las coordenadas para visualización."""
    return {nombre: {"lat": lat, "lng": lng} for nombre, (lat, lng) in PROVINCIAS.items()}
