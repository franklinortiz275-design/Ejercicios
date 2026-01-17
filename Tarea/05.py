edad = int(input("Edad: "))
if edad >= 18:
    print("Puedes votar")
else:
    print(f"Te faltan {18 - edad} años para votar")