import pandas as pd
import matplotlib.pyplot as plt

def analizar_resultados():
    print("--- AUTOMATIZACIÓN DE MÉTRICAS OBLIGATORIAS ---\n")
    
    # 0. Pedir los datos de evicción (obtenidos directo del motor Redis)
    try:
        ev_uni = float(input("Ingresa las llaves borradas (evicted_keys) de la prueba UNIFORME: "))
        ev_zipf = float(input("Ingresa las llaves borradas (evicted_keys) de la prueba ZIPF: "))
    except ValueError:
        print("Por favor, ingresa solo números.")
        return

    print("\nIniciando análisis de datos de los CSV...\n")
    
    # 1. Cargar los DataFrames
    try:
        df_uni = pd.read_csv('traffic_generator/metricas_uniforme.csv')
        df_zipf = pd.read_csv('traffic_generator/metricas_zipf.csv')
    except FileNotFoundError:
        print("Error: No se encontraron los archivos CSV.")
        return

    # 2. Función interna para calcular TODAS las métricas oficiales 
    def calcular_metricas(df, nombre, evictions):
        total_req = len(df)
        hits = len(df[df['cache_status'] == 'HIT'])
        misses = len(df[df['cache_status'] == 'MISS'])
        
        # Hit Rate: (hits / total)
        hit_rate = hits / total_req
        
        # Latencias p50 y p95
        p50 = df['latencia_segundos'].quantile(0.50)
        p95 = df['latencia_segundos'].quantile(0.95)
        
        # Tiempo total del experimento y Throughput
        tiempo_total_segundos = df['latencia_segundos'].sum() 
        throughput = total_req / tiempo_total_segundos
        
        # --- CÁLCULO DE CACHE EFFICIENCY ---
        t_cache = df[df['cache_status'] == 'HIT']['latencia_segundos'].mean()
        t_db = df[df['cache_status'] == 'MISS']['latencia_segundos'].mean()
        
        t_cache = 0 if pd.isna(t_cache) else t_cache
        t_db = 0 if pd.isna(t_db) else t_db
        
        cache_efficiency = ((hits * t_cache) + (misses * t_db)) / total_req
        
        # --- NUEVO: CÁLCULO EXACTO DE EVICTION RATE ---
        tiempo_total_minutos = tiempo_total_segundos / 60.0
        eviction_rate = evictions / tiempo_total_minutos
        
        print(f"--- RESULTADOS: DISTRIBUCIÓN {nombre.upper()} ---")
        print(f"Hit Rate:         {hit_rate:.2%} ({hits} hits de {total_req})")
        print(f"Latencia p50:     {p50:.4f} seg")
        print(f"Latencia p95:     {p95:.4f} seg")
        print(f"Throughput:       {throughput:.2f} req/seg")
        print(f"Cache Efficiency: {cache_efficiency:.5f} seg")
        print(f"Eviction Rate:    {eviction_rate:.2f} evicciones/minuto")
        print(f"(Tiempo de prueba: {tiempo_total_minutos:.2f} minutos)\n")
        
        return hit_rate, p50, p95, throughput

    # Calcular y mostrar en consola cruzando DataFrames con los inputs
    hr_u, p50_u, p95_u, t_u = calcular_metricas(df_uni, "Uniforme", ev_uni)
    hr_z, p50_z, p95_z, t_z = calcular_metricas(df_zipf, "Zipf", ev_zipf)

    # ==========================================
    # 3. GENERACIÓN DE GRÁFICOS PARA LATEX
    # ==========================================
    
    distribuciones = ['Uniforme', 'Zipf']
    colores = ['#4C72B0', '#DD8452'] 

    plt.figure(figsize=(8, 5))
    plt.bar(distribuciones, [hr_u * 100, hr_z * 100], color=colores)
    plt.title('Comparación de Hit Rate por Distribución de Tráfico')
    plt.ylabel('Hit Rate (%)')
    plt.ylim(0, 115) 
    for i, v in enumerate([hr_u, hr_z]):
        plt.text(i, v * 100 + 2, f"{v:.2%}", ha='center', fontweight='bold')
    plt.savefig('grafico_hit_rate.png', bbox_inches='tight', dpi=300)
    plt.close()

    x = [0, 1]
    width = 0.35
    fig, ax = plt.subplots(figsize=(8, 5))
    rects1 = ax.bar([i - width/2 for i in x], [p50_u, p50_z], width, label='p50 (Mediana)', color='#55A868')
    rects2 = ax.bar([i + width/2 for i in x], [p95_u, p95_z], width, label='p95 (Extremos)', color='#C44E52')

    ax.set_ylabel('Latencia (Segundos)')
    ax.set_title('Percentiles de Latencia: p50 vs p95')
    ax.set_xticks(x)
    ax.set_xticklabels(distribuciones)
    ax.legend()
    plt.savefig('grafico_latencias.png', bbox_inches='tight', dpi=300)
    plt.close()

    print("¡Análisis completado! Se actualizaron los gráficos.")

if __name__ == "__main__":
    analizar_resultados()