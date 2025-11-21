# Simulación de Peticiones HTTP

Este proyecto implementa una aplicación web simple para realizar y analizar peticiones HTTP utilizando la Fetch API de JavaScript.

## Estructura del Proyecto

- `index.html` - Interfaz web para realizar peticiones HTTP GET
- `index.py` - Servidor HTTP simple en Python para servir la aplicación

## Características

- Campo de entrada para especificar el ID del recurso a consultar
- Peticiones GET a JSONPlaceholder API
- Visualización de la respuesta JSON
- Análisis detallado de la petición HTTP incluyendo:
  - URL solicitada
  - Método HTTP utilizado
  - Tiempo de respuesta
  - Código de estado HTTP
  - Request headers
  - Response headers
  - Política de CORS aplicable

## Uso

1. Ejecutar el servidor local:
   ```bash
   python index.py
   ```

2. Abrir el navegador en `http://localhost:8000`

3. Ingresar un ID de post (1-100) y hacer clic en "Realizar GET"

## Resultados de Pruebas

| Método | URL | Código de estado | Tiempo respuesta | Observaciones CORS |
|--------|-----|------------------|------------------|-------------------|
| GET | https://jsonplaceholder.typicode.com/posts/1 | 200 | - | Access-Control-Allow-Origin: * |
| GET | https://jsonplaceholder.typicode.com/posts/2 | 200 | - | Access-Control-Allow-Origin: * |
| GET | https://jsonplaceholder.typicode.com/posts/3 | 200 | - | Access-Control-Allow-Origin: * |

*Nota: Complete esta tabla con los resultados de sus propias pruebas, incluyendo el tiempo de respuesta medido en milisegundos.*
