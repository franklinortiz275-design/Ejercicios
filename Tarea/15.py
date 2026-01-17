# Tipo de Triángulo
a = float(input("Lado 1: "))
b = float(input("Lado 2: "))
c = float(input("Lado 3: "))

# Verificar si es un triángulo válido
if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Triángulo equilátero")
    elif a == b or a == c or b == c:
        print("Triángulo isósceles")
    else:
        print("Triángulo escaleno")
else:
    print("Estos lados no forman un triángulo válido")