import sys

def main():
    print("Argumentos recibidos:", sys.argv)

    if len(sys.argv) > 1:
        nombre = sys.argv[1]
        # Extensión: edad y ciudad
        edad = sys.argv[2] if len(sys.argv) > 2 else "desconocida"
        ciudad = sys.argv[3] if len(sys.argv) > 3 else "desconocida"
        print(f"Hola, {nombre} 👋. Edad: {edad}, Ciudad: {ciudad}")
    else:
        print("No se proporcionó ningún argumento")

if __name__ == "__main__":
    main()
