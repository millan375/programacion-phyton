phyton.py
def pedir_cantidad():
    while True:
        try:
            cantidad = int(input("Cuántos números desea ingresar?: "))
            if cantidad > 0:
                return cantidad
            else:
                print("La cantidad debe ser mayor a cero.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

def pedir_acumulado(cantidad):
    acumulado = 0
    for i in range(cantidad):
        while True:
            try:
                numero = float(input(f"Ingrese el número {i+1}: "))
                acumulado += numero
                break
            except ValueError:
                print("Por favor, ingrese un número válido.")
    return acumulado

def crear_mensaje():
    print("El resultado de la suma es: "+ str(acumulado))
    


cantidad = pedir_cantidad()
acumulado = pedir_acumulado(cantidad)
mensaje = crear_mensaje()