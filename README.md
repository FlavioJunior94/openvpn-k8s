# Projeto OpenVPN Kubernetes DevOps

Este projeto configura um servidor OpenVPN em um cluster Kubernetes com 3 pods/nodes, uma interface web para gerenciamento de usuários e uma esteira CI/CD com Jenkins.

## Estrutura
- `k8s/`: Manifests Kubernetes para OpenVPN e serviços.
- `web/`: Código da interface web de gerenciamento.
- `scripts/`: Scripts auxiliares para setup e testes.
- `docs/`: Documentação adicional.
- `note/`: Anotações pessoais (ignoradas pelo Git).
- `variables.env`: Variáveis de configuração.

## Setup Inicial
1. Edite `variables.env` com seus IPs e configurações.
2. Para desenvolvimento: use Minikube ou Kind para emular 3 nodes.
3. Para produção: implante em 3 VMs on-premises dentro da sua empresa.
4. O padrão do projeto usa `1194 UDP` para OpenVPN, mas você pode ajustar `VPN_PORT` em `variables.env` conforme as regras de rede.

## Cenários de teste
- Casa com IP dinâmico: faça NAT/port-forward do seu roteador para o node K8s e, se quiser, use DNS dinâmico para um nome fixo.
- Empresa com IP fixo: mapeie o IP público para o node Kubernetes e exponha o serviço via `NodePort` ou balanceador.

## Observações
- `variables.env` documenta as configurações do projeto.
- `k8s/openvpn-configmap.yaml` controla as rotas e a filtragem de tráfego.
- `k8s/openvpn-service.yaml` deve ser ajustado conforme o ambiente de rede: `NodePort` em on-premises ou `LoadBalancer` em nuvem.

## Próximos Passos
- Configurar Kubernetes manifests.
- Desenvolver interface web.
- Criar pipeline Jenkins.