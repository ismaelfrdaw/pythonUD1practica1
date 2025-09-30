nombre = input("Introduce tu nombre: ")
edad = int (input("Introduce tu edad: "))
altura = float (input("Introduce tu altura: "))
peso = float (input("Introduce tu peso: "))

def saludar(nombre):
    return f"¡Hola {nombre}, bienvenido!"

def calcularimc(peso, altura):
    return peso/ (altura**2)

print (saludar(nombre))
print(f"Tu IMC es: {calcularimc(peso, altura):.2f}")


