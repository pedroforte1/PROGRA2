def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b

print("Calculadora simple")
print("Operaciones: suma, resta, multiplicacion, division")
op = input("Elige una operación: ")
x = float(input("Primer número: "))
y = float(input("Segundo número: "))

if op == "suma":
    print("Resultado:", suma(x, y))
elif op == "resta":
    print("Resultado:", resta(x, y))
elif op == "multiplicacion":
    print("Resultado:", multiplicacion(x, y))
elif op == "division":
    print("Resultado:", division(x, y))
else:
    print("Operación para nada válida")