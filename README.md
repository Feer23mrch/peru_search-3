### Instalación y ejecución
1. Preparar el entorno
Abra su terminal (CMD o PowerShell) y asegúrese de estar posicionado directamente dentro de la carpeta raíz del proyecto (donde se encuentra el archivo app.py).

2. Instalar dependencias
Para evitar conflictos con múltiples instalaciones de Python en el sistema, instale todas las librerías necesarias ejecutando el siguiente comando:


### 1. Instalar dependencias

```bash
pip install flask
python -m pip install -r requirements.txt

```
### 2. Configurar API Key de Google Maps

Abre `templates/index.html` y reemplaza `YOUR_API_KEY` con tu clave:

```html
<script async defer
  src="https://maps.googleapis.com/maps/api/js?key=TU_CLAVE_AQUI&callback=initMap">
</script>
```

### 3. Ejecutar el servidor

```bash
python app.py
```

### 4. Abrir en el navegador

```bash
http://localhost:5000

```





## API REST

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/api/provincias` | GET | Lista de 196 provincias con coordenadas |
| `/api/buscar` | POST | Ejecuta algoritmos seleccionados |
| `/api/experimentos` | GET | Corre 4 casos de prueba predefinidos |

### Ejemplo de petición `/api/buscar`

```json
POST /api/buscar
{
  "origen": "Lima",
  "destino": "Cusco",
  "algoritmos": ["dfs", "bfs", "greedy", "astar", "genetico"]
}
```

### Respuesta

```json
{
  "origen": "Lima",
  "destino": "Cusco",
  "resultados": [
    {
      "algoritmo": "A*",
      "ruta": ["Lima", "Huancayo", "Cusco"],
      "distancia_km": 1052.3,
      "nodos_explorados": 47,
      "tiempo_ms": 2.14,
      "encontrado": true,
      "coordenadas_ruta": [...]
    }
  ]
}
```

## Métricas evaluadas

- **Distancia total** (km) — calidad de la solución
- **Tiempo de ejecución** (ms) — eficiencia
- **Nodos explorados** — costo computacional
- **Saltos** — número de provincias intermedias

## Casos de experimento predefinidos

1. Lima → Cusco
2. Piura → Tacna
3. Tumbes → Tambopata (Madre de Dios)
4. Maynas (Loreto) → Mariscal Nieto (Moquegua)

# Búsqueda en Grafos — Perú 🗺️

Evaluación comparativa de algoritmos de búsqueda y optimización sobre el mapa geográfico del Perú (196 provincias).
## Estructura del proyecto
```
peru_search/
├── app.py                  ← Servidor Flask (API REST)
├── runner.py               ← Orquestador de algoritmos
├── requirements.txt
├── data/
│   ├── provincias.py       ← 196 provincias con coordenadas lat/lng
│   └── grafo.py            ← Construcción del grafo + función Haversine
├── algorithms/
│   ├── dfs.py              ← Depth First Search
│   ├── bfs.py              ← Breadth First Search
│   ├── greedy.py           ← Greedy Best First Search
│   ├── astar.py            ← A* (A-Star)
│   └── genetico.py         ← Algoritmo Genético
└── templates/
    └── index.html          ← Frontend web interactivo (Google Maps)
```