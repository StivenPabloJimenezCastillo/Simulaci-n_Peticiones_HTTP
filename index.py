import http.server
import socketserver
import os

PORT = 8000

# Change to the directory of the script
os.chdir(os.path.dirname(__file__))

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Servidor ejecutándose en http://localhost:{PORT}")
    httpd.serve_forever()