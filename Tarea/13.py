entrada = input("Ingresa una letra: ").lower()

if len(entrada) != 1:
    print("Por favor, ingresa solo un carácter.")
elif not entrada.isalpha():
    print("Por favor, ingresa una letra (a-z).")
elif entrada in "aeiou":
    print(f"'{entrada}' es una vocal")
else:
    print(f"'{entrada}' es una consonante")