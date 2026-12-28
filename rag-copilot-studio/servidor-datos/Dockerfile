# Contexto de construcción: la carpeta rag-copilot-studio (incluye los CSV de materiales/)
#   docker build -f servidor-datos/Dockerfile -t frasohome-mcp .
FROM python:3.12-slim

WORKDIR /app
COPY servidor-datos/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY servidor-datos/frasohome_mcp ./frasohome_mcp
COPY materiales/Datos_Estructurados ./datos

ENV FS_DATOS_DIR=/app/datos \
    FS_MEMORIA_SQLITE=/tmp/memoria.db \
    PORT=8000 \
    PYTHONUNBUFFERED=1

RUN useradd --create-home --uid 1000 app
USER app
EXPOSE 8000
CMD ["python", "-m", "frasohome_mcp"]
