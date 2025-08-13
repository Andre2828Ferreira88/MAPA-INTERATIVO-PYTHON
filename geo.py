import geopandas as gpd
import osmnx as ox
import geobr
import folium
from geopy.geocoders import Nominatim
import time

# --------------------------
# MUNICÍPIOS
# --------------------------
muni = geobr.read_municipality(code_muni='SP', year=2020)
capital_sp = muni[muni['name_muni'] == 'São Paulo']

grupo_Roxo_Escuro = ['Franco Da Rocha','Francisco Morato']
grupo_azul_escuro = ['Guararema', 'Salesópolis']
grupo_verde_escuro = ['Barueri', 'Cajamar','Carapicuíba','Itapevi','Pirapora Do Bom Jesus', 'Santana De Parnaíba']
grupo_laranja = ['Arujá','Biritiba Mirim','Guarulhos','Itaquaquecetuba', 'Mogi Das Cruzes', 'Santa Isabel']
grupo_cinza_escuro = ['Diadema', 'São Bernardo Do Campo']
grupo_vermelho_escuro = ['Mauá','Santo André','São Caetano Do Sul','Ribeirão Pires', 'Rio Grande Da Serra']
grupo_ciano = ['']
grupo_azul = ['Suzano', 'Poá', 'Ferraz De Vasconcelos']
grupo_amarelo = ['Mairiporã']
grupo_verde = ['Caieiras']
grupo_rosa = ['Osasco']
grupo_roxo = ['Cotia','Embu Das Artes','Itapecerica Da Serra','Juquitiba','São Lourenço Da Serra','Taboão Da Serra','Vargem Grande Paulista']
grupo_cinza = ['Embu-Guaçu']

grupo_Roxo_Escuro = muni[muni['name_muni'].isin(grupo_Roxo_Escuro)]
gdf_azul_escuro = muni[muni['name_muni'].isin(grupo_azul_escuro)]
gdf_rosa = muni[muni['name_muni'].isin(grupo_rosa)]
gdf_laranja = muni[muni['name_muni'].isin(grupo_laranja)]
gdf_cinza_escuro = muni[muni['name_muni'].isin(grupo_cinza_escuro)]
gdf_vermelho_escuro = muni[muni['name_muni'].isin(grupo_vermelho_escuro)]
gdf_azul = muni[muni['name_muni'].isin(grupo_azul)]
gdf_amarelo = muni[muni['name_muni'].isin(grupo_amarelo)]
gdf_verde = muni[muni['name_muni'].isin(grupo_verde)]
gdf_roxo = muni[muni['name_muni'].isin(grupo_roxo)]
gdf_cinza = muni[muni['name_muni'].isin(grupo_cinza)]
gdf_verde_escuro = muni[muni['name_muni'].isin(grupo_verde_escuro)]
gdf_ciano = muni[muni['name_muni'].isin(grupo_ciano)]
# --------------------------
# MAPA BASE
# --------------------------
m = folium.Map(location=[-23.55, -46.63], zoom_start=10, tiles='cartodbpositron')

folium.GeoJson(capital_sp, name='São Paulo Capital', style_function=lambda x: {
    'fillColor': 'lightgray', 'color': 'black', 'weight': 1, 'fillOpacity': 0.6
}).add_to(m)

def add_group(gdf, color, name):
    folium.GeoJson(gdf, name=name, style_function=lambda x: {
        'fillColor': color, 'color': color, 'weight': 1, 'fillOpacity': 0.7
    }).add_to(m)

add_group(grupo_Roxo_Escuro, 'violet', 'Grupo roxo escuro')
add_group(gdf_azul_escuro, 'darkblue', 'Grupo Azul escuro')
add_group(gdf_rosa, 'pink', 'Grupo rosa' )
add_group(gdf_laranja, 'orange', 'Grupo laranja')
add_group(gdf_cinza_escuro, 'darkslategray', 'Grupo cinza escuro')
add_group(gdf_azul, 'blue', 'grupo azul')
add_group(gdf_amarelo, 'yellow', 'grupo amarelo')
add_group(gdf_verde, 'green','grupo verde')
add_group(gdf_roxo, 'purple', 'grupo roxo')
add_group(gdf_cinza, 'slategrey', 'grupo cinza')
add_group(gdf_vermelho_escuro, 'darkred', 'grupo vermelho escuro')
add_group(gdf_verde_escuro, 'darkgreen', 'grupo verde escuro')
add_group(gdf_ciano, 'lightblue', 'grupo ciano')

# --------------------------
# BAIRROS ESPECÍFICOS
# --------------------------

geolocator = Nominatim(user_agent="mapa_bairros_andre")

# Lista com os bairros que você quer marcar
bairros = [

    {"nome": "Cangaiba", "cidade": "São Paulo", "cor": "orange"},
    {"nome": "Ermelino Matarazzo", "cidade": "São Paulo", "cor": "orange"},
    {"nome": "Itaim Paulista", "cidade": "São Paulo", "cor": "orange"},
    {"nome": "Vila Curuçá", "cidade": "São Paulo", "cor": "orange"},
    {"nome": "São Miguel", "cidade": "São Paulo", "cor": "orange"},
    {"nome": "Vila Jacuí", "cidade": "São Paulo", "cor": "orange"},
    {"nome": "Jardim Helena", "cidade": "São Paulo", "cor": "orange"},
    
    
    
    {"nome": "São Lucas", "cidade": "São Paulo", "cor": "darkred"},
    {"nome": "São Rafael", "cidade": "São Paulo", "cor": "darkred"},
    {"nome": "Sapopemba", "cidade": "São Paulo", "cor": "darkred"},
    {"nome": "Vila Prudente", "cidade": "São Paulo", "cor": "darkred"},
    
    
    {"nome": "Bela Vista", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Cambuci", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Cursino", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Ipiranga", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Jabaquara", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Liberdade", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Sacomã", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Vila Da Saúde", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Sé", "cidade": "São Paulo", "cor": "lightblue"},
    {"nome": "Vila Mariana", "cidade": "São Paulo", "cor": "lightblue"},
    
    
    {"nome": "Bom Retiro", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Brás", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Jaçanã", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Mandaqui", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Pari", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Tucuruvi", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Vila Guilherme", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Tiradentes", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Vila Maria", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Vila Medeiros", "cidade": "São Paulo", "cor": "beige"},
    {"nome": "Santana", "cidade": "São Paulo", "cor": "beige", "lat": -23.4942, "lon": -46.6259},
    {"nome": "Tremembé", "cidade": "São Paulo", "cor": "beige", "lat": -23.4561, "lon": -46.6217}, #nao esta achando
    
    
   {"nome": "Anhanguera", "cidade": "São Paulo", "cor": "green", "lat": -23.4183, "lon": -46.7961},
    {"nome": "Barra Funda", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Brasilândia", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Cachoeirinha", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Casa Verde", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Consolação", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Freguesia Do Ó", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Vila Jaguara", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Jaraguá", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Lapa", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Limão", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Perdizes", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Vila Perus", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Vila Pirituba", "cidade": "São Paulo", "cor": "green"},
    {"nome": "República", "cidade": "São Paulo", "cor": "green"},
    {"nome": "Santa Cecilia", "cidade": "São Paulo", "cor": "green"},
    {"nome": "São Domingos", "cidade": "São Paulo", "cor": "green"},
    
    
    {"nome": "Alto de Pinheiros", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Campo Belo", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Campo Limpo", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Capão Redondo", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Itaim Bibi", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Jaguaré", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Jardim Paulista", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Jardim São Luís", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Morumbi", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Pinheiros", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Santo Amaro", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Vila Andrade", "cidade": "São Paulo", "cor": "pink"},
    {"nome": "Vila Leopoldina", "cidade": "São Paulo", "cor": "pink"},
    
    {"nome": "Butantã", "cidade": "São Paulo", "cor": "purple"},
    {"nome": "Raposo Tavares", "cidade": "São Paulo", "cor": "purple"},
    {"nome": "Rio Pequeno", "cidade": "São Paulo", "cor": "purple"},
    {"nome": "Vila Sonia", "cidade": "São Paulo", "cor": "purple"},
    
    
    {"nome": "Campo Grande", "cidade": "São Paulo", "cor": "lightgray"},
    {"nome": "Cidade Ademar", "cidade": "São Paulo", "cor": "lightgray"},
    {"nome": "Cidade Dutra", "cidade": "São Paulo", "cor": "lightgray"},
    {"nome": "Grajaú", "cidade": "São Paulo", "cor": "lightgray"},
    {"nome": "Jardim Angela", "cidade": "São Paulo", "cor": "lightgray"},
    {"nome": "Marsilac", "cidade": "São Paulo", "cor": "lightgray"},
    {"nome": "Parelheiros", "cidade": "São Paulo", "cor": "lightgray"},
    {"nome": "Pedreira", "cidade": "São Paulo", "cor": "lightgray", "lat": -23.6796, "lon": -46.6423},
    {"nome": "Socorro", "cidade": "São Paulo", "cor": "lightgray", "lat": -23.6815, "lon": -46.7033},
    
    
    {"nome": "Água Rasa", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Aricanduva", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Artur Alvim", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Belém", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Vila Carrão", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Cidade Líder", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Guaianases", "cidade": "São Paulo", "cor": "darkblue"},
     {"nome": "Iguatemi", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Itaquera", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "José Bonifácio", "cidade": "São Paulo", "cor": "darkblue", "lat": -23.5290, "lon": -46.4647},
    {"nome": "Lajeado", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Mooca", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Parque do Carmo", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Penha", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Pte. Rasa", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "São Mateus", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Tatuapé", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Vila Formosa", "cidade": "São Paulo", "cor": "darkblue"},
    {"nome": "Vila Matilde", "cidade": "São Paulo", "cor": "darkblue"},
    
    
    
    
    
    
]

for bairro in bairros:
    if "lat" in bairro and "lon" in bairro:
        latitude = bairro["lat"]
        longitude = bairro["lon"]
    else:
        endereco = f"{bairro['nome']}, {bairro['cidade']}, SP, Brazil"
        try:
            location = geolocator.geocode(endereco)
            if location:
                latitude = location.latitude
                longitude = location.longitude
            else:
                print(f"Não encontrado: {endereco}")
                continue
            time.sleep(1)
        except Exception as e:
            print(f"Erro ao buscar {endereco}: {e}")
            continue
    
    folium.Marker(
        location=[latitude, longitude],
        popup=f"{bairro['nome']} - {bairro['cidade']}",
        icon=folium.Icon(color=bairro.get("cor", "red"), icon='info-sign')
    ).add_to(m)
# --------------------------
# SALVAR/EXIBIR
# --------------------------
m.save('mapa_interativo.html')
m
