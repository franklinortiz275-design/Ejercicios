precio = float(input("Ingresa el precio del producto: $"))

if precio > 100:
    descuento = precio * 0.15
    precio_final = precio - descuento
    print(f"Descuento aplicado: ${descuento:.2f}")
else:
    precio_final = precio
    print("Sin descuento (precio menor o igual a $100)")

print(f"Precio final: ${precio_final:.2f}")