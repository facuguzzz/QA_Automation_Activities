def check_input(): 
    ok = False
    while(not ok): 
        try:
            a = int(input())
        except ValueError:
            print("# Ingresa un numero entero!!")
            continue

        else:
            ok = True
    return a

    
    

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero.")
    return a / b



def calculadora():
    print("CALCULADORA")
    print()

    print("Ingresa el primer valor: ")
    first = check_input()
    print()
    print("Ingresa el segundo valor: ")
    second = check_input()
    print()


    print(''' Selecciona una opcion:
        1) +
        2) -
        3) *
        4) /
        ''')
        
    while(True):
        opcion = input()
        if opcion == '1': resultado = sumar(first, second)
        elif opcion == '2': resultado = restar(first, second)
        elif opcion == '3': resultado = multiplicar(first, second)
        elif opcion == '4': resultado = dividir(first, second)
        else:
            print("Opción inválida.")
            continue
        break

    print(f"Resultado: {resultado}")



if __name__ == '__main__':
    calculadora()