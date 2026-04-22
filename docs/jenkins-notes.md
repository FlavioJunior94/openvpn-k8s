# Pipeline Jenkins
# Dois pipelines separados para dev e prod.
# 1. Crie dois jobs no Jenkins: "vpn-dev" e "vpn-prod".
# 2. Para cada job, configure como "Pipeline from SCM", aponte para este repositório GitHub.
# 3. No campo "Script Path", use "Jenkinsfile-dev" para dev e "Jenkinsfile-prod" para prod.
# 4. Adicione credenciais para Docker registry (apenas para prod) e Kubernetes (kubectl config).
# 5. Execute: dev faz build e deploy local; prod inclui push e deploy completo.