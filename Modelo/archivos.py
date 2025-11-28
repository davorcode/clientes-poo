import json 
from .cliente import Cliente, Cliente_premium

def guardar_clientes(lista, ruta = "clientes.json"):
    data = [cliente.para_json() for cliente in lista]
    with open (ruta, "w", encoding = "utf-8") as f: 
        json.dump(data, f, indent = 4)

def cargar_clientes(ruta = "clientes.json"):
    try:
        with open (ruta, "r", encoding = "utf-8") as f:
            data = json.load(f)
        return [Cliente.desde_json(c) for c in data]
    except FileNotFoundError:
        return []
    
