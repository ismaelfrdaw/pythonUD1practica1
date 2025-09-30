nombre = input ("Introduce tu nombre: ")

while True:
    try:
        edad = int(input ("Introduce tu edad: "))
        break
    except ValueError:
        print ("Introduce un número valido")

while True:
    try:
        altura = float(input ("Introduce tu altura exacta en metros con los decimales: "))
        break
    except ValueError:
        print ("Introduce los decimales de manera correcta.")        

print(f"Hola {nombre}, tienes {edad} años y mides {altura} metros.")
print("Nombre:", (nombre))
print("Edad:", int (edad))
print("Altura:", float(altura))