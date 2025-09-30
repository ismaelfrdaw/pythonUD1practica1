entrada = input("Introduce números separados por coma: ")

lista = [int(x) for x in entrada.split(",")]

suma = sum(lista)
promedio = suma / len(lista)
maximo = max(lista)
minimo = min(lista)

print(f"La suma es {suma}, el promedio es {promedio}, el máximo {maximo}, el mínimo {minimo}")
