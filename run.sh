
#!/bin/bash
# Script para ejecutar la aplicación YouTube Downloader

echo "=== YouTube Downloader ==="
echo "Iniciando aplicación..."

# Navegar al directorio del script
cd "$(dirname "$0")"

# Verificar si existe el entorno virtual
if [ ! -d ".venv" ]; then
    echo "Creando entorno virtual..."
    python3 -m venv .venv
fi

# Activar entorno virtual
echo "Activando entorno virtual..."
source .venv/bin/activate

# Instalar dependencias si no están instaladas
echo "Verificando dependencias..."
pip install -q -r requirements.txt

# Ejecutar la aplicación
echo "Ejecutando YouTube Downloader..."
python main.py

echo "Aplicación cerrada."
