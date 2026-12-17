numero1 = float(input("Ingresa el dividendo: "))
numero2 = float(input("Ingresa el divisor: "))

# Controlamos que no se divida entre cero
if numero2 == 0:
    print("❌ No se puede dividir entre cero")
else:
    division = numero1 / numero2
    print(f"El resultado de la división es: {division}")