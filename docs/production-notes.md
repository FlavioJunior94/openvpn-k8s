# Notas para produção
# 1. Implante em cluster Kubernetes com 3 nodes (VMs separadas).
# 2. Substitua $(PUBLIC_IP) no service.yaml pelo IP público fixo.
# 3. Gere certificados OpenVPN: use easy-rsa ou ovpn_initpki.
# 4. Para filtragem: ajuste routes no configmap baseado em ALLOWED_RANGES.
# 5. Use NetworkPolicy para isolamento se necessário.