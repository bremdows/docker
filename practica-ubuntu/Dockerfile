# En el archivo de configuraciòn se realizan todos los pasos que normalmente se deberian realizar de forma manual y esto se puede definir gracias a la variedad de comandos existentes en docker

# Replica la imagen de ubuntu:version
FROM ubuntu:22.04

# Ejecuta los siguientes comandos para la instalaciòn de python en ubuntu
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip

# Permite actualizar el directorio de trabajo (lo crea si no existe y cambia el directorio a la misma)

WORKDIR /app
COPY requirements.txt .

RUN pip3 install -r requirements.txt

# Copiar de la carpeta app a la ./app (del contenedor)
COPY app/ ./app/

CMD [ "python3",  "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]