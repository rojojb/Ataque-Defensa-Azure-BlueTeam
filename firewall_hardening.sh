#!/bin/bash

echo "========================================="
echo "CONFIGURACIÓN BÁSICA DEL FIREWALL"
echo "========================================="

# Limpiar reglas existentes
iptables -F

# Política básica del firewall
iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT ACCEPT

# Permitir tráfico local
iptables -A INPUT -i lo -j ACCEPT

# Permitir conexiones ya establecidas
iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT

# Habilitar acceso SSH (Puerto 22)
iptables -A INPUT -p tcp --dport 22 -j ACCEPT

echo ""
echo "Firewall configurado correctamente."
echo "Acceso SSH habilitado."
echo "Puertos innecesarios restringidos."

echo ""
echo "Reglas actuales:"
iptables -L