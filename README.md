# 🧠 Sistema de Caching Distribuido

**Autores:** Diego Antonio Franco López, Vicente Calderón
**Asignatura:** Sistemas Distribuidos
**Universidad:** Universidad Diego Portales (UDP) – Escuela de Informática y Telecomunicaciones

🎥 **Demo del sistema:** *(agrega aquí tu link de YouTube)*

---

## 📌 Descripción

Este proyecto implementa un **sistema distribuido con caché en memoria** diseñado para evaluar el impacto de distintas configuraciones de caching sobre el rendimiento de consultas analíticas.

El sistema simula un entorno de alta concurrencia donde múltiples clientes generan solicitudes sobre datos geoespaciales (basados en Google Open Buildings Dataset), incorporando una capa de caché para optimizar tiempos de respuesta.

Se analizan métricas clave como:

* ⏱️ Latencia
* 🚀 Throughput
* 🎯 Hit Rate / Miss Rate
* 🔄 Eviction Rate

---

## ⚙️ Tecnologías Utilizadas

El sistema fue construido utilizando un stack moderno orientado a microservicios:

* 🐍 Python
* ⚡ FastAPI (API backend asíncrona)
* 🧠 Redis (caché en memoria)
* 🐳 Docker
* 📦 Docker Compose
* 📊 Pandas y NumPy

---

## 🏗️ Arquitectura

El sistema sigue un enfoque de **microservicios desacoplados**, donde cada componente cumple una función específica:

```
[ Traffic Generator ] → [ Cache (Redis) ] → [ Backend ] → [ Metrics ]
```

### 🔹 Componentes

* **`traffic_generator/`**
  Genera tráfico sintético usando distribuciones:

  * Uniforme
  * Zipf (simula comportamiento real)

* **`cache_system/`**
  Gestiona la caché utilizando Redis:

  * TTL configurable
  * Políticas de reemplazo (LRU, LFU)

* **`response_generator/`**
  Backend que:

  * Carga datos en memoria
  * Resuelve consultas analíticas (Q1–Q5)

* **`analisis.py`**
  Procesa logs y genera métricas + gráficos

* **`docker-compose.yml`**
  Orquesta todo el sistema

---

## 🔁 Flujo del Sistema

1. El generador de tráfico envía requests HTTP
2. La caché verifica si existe la respuesta

   * ✅ Hit → responde inmediatamente
   * ❌ Miss → pasa al backend
3. El backend procesa la consulta
4. Se guarda el resultado en caché
5. Se registran métricas

---

## 🚀 Cómo Ejecutar el Proyecto

### 1️⃣ Clonar repositorio

```bash
git clone https://github.com/TU_USUARIO/TU_REPO.git
cd TU_REPO
```

---

### 2️⃣ Configurar variables de entorno

Crear archivo `secreto.env`:

```env
REDIS_HOST=cache_system
REDIS_PORT=6379
```

---

### 3️⃣ Levantar servicios

```bash
docker-compose up --build
```

Esto iniciará:

* Redis
* Backend
* Generador de tráfico
* Sistema de métricas

---

### 4️⃣ Ejecutar análisis

Una vez finalizada la simulación:

```bash
python analisis.py
```

---

## 📊 Experimentos

El sistema permite evaluar distintas configuraciones:

* 🧠 Tamaño de caché:

  * 2 MB
  * 50 MB
  * 200 MB
  * 500 MB

* 🔄 Políticas:

  * LRU
  * LFU

* 📈 Distribuciones:

  * Uniforme
  * Zipf

* ⏳ TTL configurable (ej: 60s)

---

## 📈 Métricas Calculadas

* Hit Rate
* Throughput (req/s)
* Latencia promedio
* Eviction Rate
* Cache Efficiency

---

## 🧪 Consultas Implementadas

* **Q1:** Conteo de edificaciones
* **Q2:** Área total y promedio
* **Q3:** Densidad de edificaciones
* **Q4:** Comparación entre zonas
* **Q5:** Distribución de confianza

---

## 📁 Estructura del Proyecto

```
.
├── traffic_generator/
├── cache_system/
├── response_generator/
├── analisis.py
├── docker-compose.yml
├── secreto.env (no incluido)
└── README.md
```

---

## 🧠 Principales Insights

* Distribución Zipf mejora significativamente el hit rate
* Aumentar memoria tiene rendimientos decrecientes
* TTL corto puede limitar el beneficio del caché
* LRU funciona mejor con localidad temporal
* LFU destaca en patrones estables

---

## 🔒 Notas

* No subir `secreto.env` (incluido en `.gitignore`)
* El sistema está diseñado para experimentación, no producción

---

## 📎 Referencias

* Google Open Buildings Dataset
* Redis Documentation
* FastAPI Documentation
* Docker Documentation
