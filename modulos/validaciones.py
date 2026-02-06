def validar_edad():
    while True:
        try:
            edad = int(input("Ingrese edad: "))
            if edad > 0:
                return edad
            else:
                print("La edad debe ser mayor a 0.")
        except ValueError:
            print("Ingrese un número válido.")