#!/bin/bash
# Script para setup de desenvolvimento local com Minikube multi-node
# Execute: bash scripts/setup-dev.sh

set -e

echo "Configurando cluster de desenvolvimento com Minikube..."

# Instalar Minikube se não tiver
if ! command -v minikube &> /dev/null; then
    echo "Instalando Minikube..."
    # Assumindo Windows/Linux, ajuste conforme necessário
    curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
    sudo install minikube-linux-amd64 /usr/local/bin/minikube
fi

# Iniciar Minikube com 3 nodes
minikube start --nodes 3 --driver=docker

# Habilitar ingress
minikube addons enable ingress

echo "Cluster de desenvolvimento pronto. Use 'minikube dashboard' para visualizar."