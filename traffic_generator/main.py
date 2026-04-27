import requests
import time
import random
import numpy as np
import csv
import sys

# Configuraciones
CACHE_URL = "http://cache_system:8000"
ZONAS = ["Z1", "Z2", "Z3", "Z4", "Z5"]
CONSULTAS = ["q1", "q2", "q3", "q4", "q5"] # ¡La Q4 ya está en la cancha!
NUM_REQUESTS = 10000  # Cantidad de "empresas" preguntando

def generar_zona_zipf():
    # La distribución Zipf hace que la Z1 salga mucho más que la Z5
    while True:
        z = np.random.zipf(1.5)
        if z <= 5:
            return ZONAS[z-1]

def ejecutar_trafico(distribucion="uniforme"):
    print(f"--- Iniciando bombardeo con distribución: {distribucion.upper()} ---")
    resultados = []
    
    for i in range(NUM_REQUESTS):
        q = random.choice(CONSULTAS)
        
        # Elegir zona principal según la matemática pedida
        if distribucion == "zipf":
            zona_principal = generar_zona_zipf()
        else:
            zona_principal = random.choice(ZONAS)
            
        # --- LÓGICA INTELIGENTE PARA PARÁMETROS (INCLUYE Q4) ---
        if q == "q4":
            # Q4 pide comparar dos zonas distintas [cite: 134-137]
            zona_secundaria = random.choice(ZONAS)
            while zona_secundaria == zona_principal:
                zona_secundaria = random.choice(ZONAS)
            
            params = {
                "zona_id_a": zona_principal,
                "zona_id_b": zona_secundaria,
                "confidence_min": round(random.uniform(0.0, 1.0), 3)
            }
            zona_log = f"{zona_principal} vs {zona_secundaria}"
        else:
            # Para Q1, Q2, Q3 y Q5 que solo usan una zona
            params = {
                "zona_id": zona_principal, 
                "confidence_min": round(random.uniform(0.0, 1.0), 3)
            }
            zona_log = zona_principal
        # --------------------------------------------------------
            
        # Disparar cronómetro
        start_time = time.time()
        try:
            res = requests.get(f"{CACHE_URL}/{q}", params=params)
            data = res.json()
            
            # Detener cronómetro
            latencia = time.time() - start_time
            
            # Saber si fue hit o miss
            origen = data.get("origen", "Error")
            estado_cache = "HIT" if "Hit" in origen else "MISS"
            
            resultados.append({
                "request_n": i+1,
                "distribucion": distribucion,
                "consulta": q,
                "zona": zona_log,
                "latencia_segundos": latencia,
                "cache_status": estado_cache
            })
            # Imprime en pantalla para ver el progreso
            print(f"Req {i+1} | {q} en {zona_log} | Estado: {estado_cache} | Tiempo: {latencia:.4f}s")
        except Exception as e:
            print(f"Error en request {i}: {e}")

    # Almacenamiento de Métricas en un CSV [cite: 42-43]
    nombre_archivo = f'metricas_{distribucion}.csv'
    keys = resultados[0].keys()
    with open(nombre_archivo, 'w', newline='') as output_file:
        dict_writer = csv.DictWriter(output_file, keys)
        dict_writer.writeheader()
        dict_writer.writerows(resultados)
    
    print(f"¡Prueba finalizada! Resultados listos en {nombre_archivo}")

if __name__ == "__main__":
    # Esperamos 5 segundos para asegurarnos que el Caché y Cerebro estén encendidos
    print("Preparando cañones... esperando 5 segundos.")
    time.sleep(5)
    
    # Leemos el argumento de la terminal (uniforme o zipf)
    tipo_dist = sys.argv[1] if len(sys.argv) > 1 else "uniforme"
    ejecutar_trafico(tipo_dist)