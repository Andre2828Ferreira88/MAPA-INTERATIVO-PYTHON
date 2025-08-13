import osmnx as ox
import geopandas as gpd
import folium

# Definir o nome da cidade
cidade = "São Paulo, São Paulo, Brazil"

# Extrair bairros do OpenStreetMap (place = neighbourhood)
bairros = ox.features_from_place(cidade, tags={"place": "neighbourhood"})

# Filtrar colunas úteis
bairros = bairros[["name", "geometry"]]

# Criar mapa
m = folium.Map(location=[-23.55, -46.63], zoom_start=11)

folium.GeoJson(bairros, name="Bairros SP", style_function=lambda x: {
    'fillColor': 'lightblue',
    'color': 'blue',
    'weight': 1,
    'fillOpacity': 0.5
}).add_to(m)

# Salvar mapa
m.save("mapa_bairros_sao_paulo.html")
m