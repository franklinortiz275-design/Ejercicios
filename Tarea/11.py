anio = int(input("Año: "))

if anio % 4 == 0:
    if anio % 100 == 0:
        if anio % 400 == 0:
            print("Bisiesto")
        else:
            print("No bisiesto")
    else:
        print("Bisiesto")
else:
    print("No bisiesto")