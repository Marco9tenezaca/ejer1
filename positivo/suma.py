suma_total = 0
cantidad = int(input("¿Cuántos números quieres sumar? "))

for i in range(cantidad):
    num = float(input(f"Ingresa el número {i+1}: "))
    suma_total = suma_total + num

print(f"La suma total es: {suma_total}")