# Interface Web
# Endpoints:
# POST /add_user: {"username": "user", "password": "pass"} -> Adiciona usuário com cert e senha criptografada.
# DELETE /delete_user: {"username": "user", "password": "pass"} -> Exclui e revoga cert.
# GET /download_config/user?password=pass -> Baixa .ovpn.
# Build: docker build -t your-registry/web-app:latest web/
# Push e implante com kubectl apply -f k8s/web-deployment.yaml