def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

print("=== Calculadora ===")
print("1. Sumar")
print("2. Restar")

opcion = input("Seleccione una opción: ")

num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

if opcion == "1":
    print("Resultado:", sumar(num1, num2))
elif opcion == "2":
    print("Resultado:", restar(num1, num2))
else:
    print("Opción no válida")