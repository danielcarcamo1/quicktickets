FROM python:3.10-slim

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiamos dependencias e instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el codigo de la API
COPY app.py .

# Variable de entorno opcional
ENV FLASK_APP=app.py

# Comando para arrancar Flask
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]