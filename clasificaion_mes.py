clasificaion_mes.py
def pedir_numerodemes():
    mes = int(input("Ingrese un número del 1 al 12 para saber el mes correspondiente: "))
    return mes
 
def clasificar_mes(mes):
    match nombre_mes := mes:
        case 1:
            return "Enero"
        case 2:
            return "Febrero"
        case 3:
            return "Marzo"
        case 4:
            return "Abril"
        case 5:
            return "Mayo"
        case 6:
            return "Junio"
        case 7:
            return "Julio"
        case 8:
            return "Agosto"
        case 9:
            return "Septiembre"
        case 10:
            return "Octubre"
        case 11:
            return "Noviembre"
        case 12:
            return "Diciembre"
        case _:
            return "Número de mes inválido. Por favor ingrese un número entre 1 y 12."

def mostrar_mes(mes):
    nombre_mes = clasificar_mes(mes)
    print(f"El mes correspondiente al {mes} es: {nombre_mes}")
    
mes = pedir_numerodemes()
clasificar_mes(mes)
mostrar_mes(mes)