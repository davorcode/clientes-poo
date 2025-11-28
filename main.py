from Modelo.cliente import Cliente, Cliente_premium
from Modelo.archivos import guardar_clientes, cargar_clientes

clientes = cargar_clientes()

nuevo = Cliente("Davor", "plisichdavor@gmail.com", "5640979-3", 1000)
premium = Cliente_premium("Juan", "juan@gmail.com", "5333444-1", 2000)

clientes.append(nuevo)
clientes.append(premium)

for c in clientes:
    print(c)

guardar_clientes(clientes)
