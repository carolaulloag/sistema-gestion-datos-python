from modulos.gestion_datos import agregar_usuario, listar_usuarios

def menu_principal():
    usuarios = []

    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Agregar usuario")
        print("2. Listar usuarios")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_usuario(usuarios)
        elif opcion == "2":
            listar_usuarios(usuarios)
        elif opcion == "3":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida, intente nuevamente.")
            continue