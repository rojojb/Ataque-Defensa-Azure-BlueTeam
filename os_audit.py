#!/usr/bin/env python3

import platform
import subprocess


def ejecutar_comando(comando):
    try:
        resultado = subprocess.check_output(
            comando,
            shell=True,
            text=True,
            stderr=subprocess.STDOUT
        )
        return resultado.strip()
    except subprocess.CalledProcessError as error:
        return f"No se pudo ejecutar el comando:\n{error.output.strip()}"


print("=" * 60)
print("AUDITORÍA DEL SISTEMA - BLUE TEAM")
print("=" * 60)

print("\n[1] INFORMACIÓN DEL SISTEMA OPERATIVO")
print(f"Sistema: {platform.system()}")
print(f"Versión: {platform.version()}")
print(f"Kernel: {platform.release()}")
print(f"Nombre del equipo: {platform.node()}")

print("\n[2] USUARIOS REGISTRADOS")
print(ejecutar_comando("cut -d: -f1 /etc/passwd"))

print("\n[3] SERVICIOS ACTIVOS")
print(ejecutar_comando("systemctl list-units --type=service --state=running --no-pager"))

print("\n[4] PUERTOS ABIERTOS")
print(ejecutar_comando("ss -tuln"))

print("\n" + "=" * 60)
print("Auditoría finalizada correctamente.")
print("=" * 60)