import requests

API_KEY = "TU_API_KEY_AQUI"  # reemplázala por tu clave real

def geocode(ciudad):
    """Devuelve coordenadas [lon, lat] de una ciudad."""
    url = f"https://nominatim.openstreetmap.org/search?q={ciudad}, Colombia&format=json&limit=1"
    r = requests.get(url, headers={'User-Agent': 'GeoCoder'})
    data = r.json()
    if data:
        return [float(data[0]['lon']), float(data[0]['lat'])]
    return None

def obtener_ruta_mas_corta(origen, destino):
    """Calcula la ruta óptima entre dos ciudades."""
    url = "https://api.openrouteservice.org/v2/directions/driving-car"
    headers = {"Authorization": API_KEY, "Content-Type": "application/json"}
    body = {"coordinates": [origen, destino], "units": "km"}
    r = requests.post(url, json=body, headers=headers)
    data = r.json()
    if "routes" not in data:
        print("Error en la respuesta de la API:", data)
        return None
    return data["routes"][0]

def mostrar_ruta(ciudad_origen, ciudad_destino):
    """Muestra distancia, duración y pasos."""
    coord_origen = geocode(ciudad_origen)
    coord_destino = geocode(ciudad_destino)
    if not coord_origen or not coord_destino:
        print("No se encontraron las coordenadas de alguna ciudad.")
        return
    ruta = obtener_ruta_mas_corta(coord_origen, coord_destino)
    if not ruta:
        print("No fue posible calcular la ruta.")
        return
    distancia = ruta["summary"]["distance"]
    duracion = ruta["summary"]["duration"] / 60
    print("\nRESULTADOS")
    print("========================================")
    print(f"Origen: {ciudad_origen}")
    print(f"Destino: {ciudad_destino}")
    print(f"Distancia total: {round(distancia, 2)} km")
    print(f"Duración estimada: {round(duracion, 2)} minutos")
    print("\nRuta sugerida:")
    for step in ruta["segments"][0]["steps"]:
        print(" -", step["instruction"])
    print("========================================")

def main():
    print("\nSISTEMA DE RUTAS ÓPTIMAS CON GRAFOS Y RECURSIVIDAD")
    print("=========================================================")
    origen = input("Ciudad origen: ").strip()
    destino = input("Ciudad destino: ").strip()
    mostrar_ruta(origen, destino)

if __name__ == "__main__":
    main()