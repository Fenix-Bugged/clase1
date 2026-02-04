num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))

if num1 == num2 or (num1 + num2) > 100:
    print("Los números son iguales o su suma es mayor a 100")
else:
    print("No se cumple ninguna de las dos condiciones")
