from modulos.validaciones import validar_edad

def agregar_usuario(lista_usuarios):
    nombre = input("Ingrese nombre: ")
    edad = validar_edad()

    usuario = {
        "nombre": nombre,
        "edad": edad
    }

    lista_usuarios.append(usuario)
    print(f"Usuario {nombre} agregado correctamente.")

def listar_usuarios(lista_usuarios):
    if not lista_usuarios:
        print("No hay usuarios registrados.")
        return

    for usuario in lista_usuarios:
        print(f"Nombre: {usuario['nombre']} - Edad: {usuario['edad']}")