# Definimos las funciones para cada operación
def sumar(x, y):
    """Esta función suma dos números"""
    return x + y

def restar(x, y):
    """Esta función resta dos números"""
    return x - y

def multiplicar(x, y):
    """Esta función multiplica dos números"""
    return x * y

def dividir(x, y):
    """Esta función divide dos números"""
    if y == 0:
        return "Error: No se puede dividir por cero."
    return x / y

# Menú principal de la calculadora
print("Selecciona una operación:")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

# Bucle para que la calculadora siga funcionando hasta que el usuario decida salir
while True:
    # Pedimos al usuario que elija una opción
    opcion = input("Introduce tu elección (1/2/3/4): ")

    # Verificamos si la elección es una de las opciones válidas
    if opcion in ('1', '2', '3', '4'):
        try:
            num1 = float(input("Introduce el primer número: "))
            num2 = float(input("Introduce el segundo número: "))
        except ValueError:
            print("Entrada inválida. Por favor, introduce un número.")
            continue

        if opcion == '1':
            print(num1, "+", num2, "=", sumar(num1, num2))

        elif opcion == '2':
            print(num1, "-", num2, "=", restar(num1, num2))

        elif opcion == '3':
            print(num1, "*", num2, "=", multiplicar(num1, num2))

        elif opcion == '4':
            print(num1, "/", num2, "=", dividir(num1, num2))
        
        # Preguntamos al usuario si quiere hacer otro cálculo
        siguiente_calculo = input("¿Quieres hacer otro cálculo? (si/no): ")
        if siguiente_calculo.lower() != 'si':
            break
    else:
        print("Opción no válida. Inténtalo de nuevo.")
