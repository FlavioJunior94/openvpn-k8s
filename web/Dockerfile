FROM python:3.9-slim

# Instalar easy-rsa e dependências
RUN apt-get update && apt-get install -y easy-rsa openvpn && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .

# Copiar easy-rsa para /app/certs
RUN cp -r /usr/share/easy-rsa /app/certs && cd /app/certs && ./easyrsa init-pki

EXPOSE 8080
CMD ["python", "app.py"]