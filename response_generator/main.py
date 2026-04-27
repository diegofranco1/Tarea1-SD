from fastapi import FastAPI
import pandas as pd

app = FastAPI()

# ==========================================
# 1. EL MAPA: Bounding boxes de las 5 zonas
# ==========================================
ZONAS = {
    "Z1": {"lat_min": -33.445, "lat_max": -33.420, "lon_min": -70.640, "lon_max": -70.600}, # Providencia
    "Z2": {"lat_min": -33.420, "lat_max": -33.390, "lon_min": -70.600, "lon_max": -70.550}, # Las Condes
    "Z3": {"lat_min": -33.530, "lat_max": -33.490, "lon_min": -70.790, "lon_max": -70.740}, # Maipú
    "Z4": {"lat_min": -33.460, "lat_max": -33.430, "lon_min": -70.670, "lon_max": -70.630}, # Santiago Centro
    "Z5": {"lat_min": -33.470, "lat_max": -33.430, "lon_min": -70.810, "lon_max": -70.760}  # Pudahuel
}

# Variable global para guardar nuestro dataset
df_edificios = None

# ==========================================
# 2. EL CONOCIMIENTO: Cargar datos al iniciar
# ==========================================
@app.on_event("startup")
def cargar_datos():
    global df_edificios
    print("Cargando dataset en memoria...")
    
    # Dataset sintético de prueba
    datos_prueba = {
        "latitude": [-33.435, -33.410, -33.510, -33.450],
        "longitude": [-70.620, -70.580, -70.760, -70.650],
        "area_in_meters": [120.5, 85.0, 200.0, 150.0],
        "confidence": [0.9, 0.6, 0.85, 0.4]
    }
    df_edificios = pd.DataFrame(datos_prueba)
    print("¡Datos cargados y listos!")

# ==========================================
# 3. LAS CONSULTAS MATEMÁTICAS (Q1, Q2, Q3)
# ==========================================

@app.get("/q1")
def q1_conteo_edificios(zona_id: str, confidence_min: float = 0.0):
    if zona_id not in ZONAS:
        return {"error": "Zona no válida. Use Z1 a Z5."}
        
    limites = ZONAS[zona_id]
    
    filtro_lat = (df_edificios['latitude'] >= limites['lat_min']) & (df_edificios['latitude'] <= limites['lat_max'])
    filtro_lon = (df_edificios['longitude'] >= limites['lon_min']) & (df_edificios['longitude'] <= limites['lon_max'])
    filtro_conf = df_edificios['confidence'] >= confidence_min
    
    resultado = df_edificios[filtro_lat & filtro_lon & filtro_conf]
    cantidad = len(resultado)
    
    return {
        "consulta": "Q1",
        "zona": zona_id,
        "confidence_min": confidence_min,
        "conteo_edificios": cantidad
    }

@app.get("/q2")
def q2_area_total(zona_id: str, confidence_min: float = 0.0):
    if zona_id not in ZONAS:
        return {"error": "Zona no válida. Use Z1 a Z5."}
        
    limites = ZONAS[zona_id]
    
    filtro_lat = (df_edificios['latitude'] >= limites['lat_min']) & (df_edificios['latitude'] <= limites['lat_max'])
    filtro_lon = (df_edificios['longitude'] >= limites['lon_min']) & (df_edificios['longitude'] <= limites['lon_max'])
    filtro_conf = df_edificios['confidence'] >= confidence_min
    
    resultado = df_edificios[filtro_lat & filtro_lon & filtro_conf]
    area_total = resultado['area_in_meters'].sum()
    
    return {
        "consulta": "Q2",
        "zona": zona_id,
        "confidence_min": confidence_min,
        "area_total_metros": float(area_total) 
    }

@app.get("/q3")
def q3_area_promedio(zona_id: str, confidence_min: float = 0.0):
    if zona_id not in ZONAS:
        return {"error": "Zona no válida. Use Z1 a Z5."}
        
    limites = ZONAS[zona_id]
    
    filtro_lat = (df_edificios['latitude'] >= limites['lat_min']) & (df_edificios['latitude'] <= limites['lat_max'])
    filtro_lon = (df_edificios['longitude'] >= limites['lon_min']) & (df_edificios['longitude'] <= limites['lon_max'])
    filtro_conf = df_edificios['confidence'] >= confidence_min
    
    resultado = df_edificios[filtro_lat & filtro_lon & filtro_conf]
    
    if resultado.empty:
        area_promedio = 0.0
    else:
        area_promedio = resultado['area_in_meters'].mean()
    
    return {
        "consulta": "Q3",
        "zona": zona_id,
        "confidence_min": confidence_min,
        "area_promedio_metros": float(area_promedio)
    }
