Programa para solicitar cantidad de números y calcular el acumulado.py

def pedir_cantidad():
    while True:
        try:
            cantidad = int(input("¿Cuántos números desea ingresar?: "))
            if cantidad > 0:
                return cantidad
            else:
                print("La cantidad debe ser mayor a cero.")
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

def pedir_numeros(cantidad):
    numeros = []
    for i in range(cantidad):
        while True:
            try:
                numero = float(input(f"Ingrese el número {i+1}: "))
                numeros.append(numero)
                break
            except ValueError:
                print("Por favor, ingrese un número válido.")
    return numeros

def calcular_acumulado(numeros):
    return sum(numeros)

if _name_ == "_main_":
    cantidad = pedir_cantidad()
    lista_numeros = pedir_numeros(cantidad)
    acumulado = calcular_acumulado(lista_numeros)
    print(f"El acumulado de los números ingresados es: {acumulado}")
"""