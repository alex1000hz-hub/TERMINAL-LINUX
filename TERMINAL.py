import os
import time
import subprocess

def terminal_linux():
    comandos = { 
        "act": update,
        "Install": install,
        "help": lambda: print("comandos".key)
    }
    while True:
        entrada = input("c/: ")
        if entrada in comandos:
            entrada.get(comandos)
        else:
            print("ese no es un comando valido")
            
def update():
    subprocess.run("sudo apt update", shell=True, check=True)
## ^^^ actualizar paquetes

def install():
    paquete = input("nombre del paquete C:/")
    subprocess.run("sudo apt install", paquete, shell=True, check=True)
## ^^intsalar
terminal_linux()
        
    