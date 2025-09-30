import sys
import emoji

def calculadora():
    if len(sys.argv) != 4:
        print("Uso: python calculadora.py <num1> <operador> <num2>")
        print("Ejemplos:")
        print("  python calculadora.py 5 + 3")
        print("  python calculadora.py 10 * 4")
        return

    try:
        num1 = float(sys.argv[1])
        operador = sys.argv[2]
        num2 = float(sys.argv[3])
    except ValueError:
        print("⚠️ Los números deben ser válidos, usa un entero o decimal.")
        return

    if operador == "+":
        resultado = num1 + num2
    elif operador == "-":
        resultado = num1 - num2
    elif operador == "*":
        resultado = num1 * num2
    elif operador == "/":
        if num2 == 0:
            print("🚫 No se puede dividir entre 0")
            return
        resultado = num1 / num2
    else:
        print(f"⚠️ El operador: '{operador}' no se reconoce. Usa alguno de estos +, -, * o /.")
        return

    print(f"✅ Resultado: {num1} {operador} {num2} = {resultado}")

if __name__ == "__main__":
    calculadora()

# Ejemplo de ejecución:
#(practica1) PS C:\Users\vespertino\Desktop\CURSOPYTHON\practica1> python ejercicio9.py 7 * 7
#✅ Resultado: 7.0 * 7.0 = 49.0