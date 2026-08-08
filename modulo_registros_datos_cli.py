# Creamos un diccionario para almacenar los registros de datos
registros_datos = {}

def registrar_datos():
    titulo = (
        '+' + '-' * 30 + '+' + '\n' + 
        '|   Modulo | Registro de Datos   |' + '\n' +
        '+' + '-' * 30 + '+' 
    )
    print(titulo)
    # input para ingreso de datos por teclado
    usuario = input("Ingrese su nombre de usuario: ")
    contraseña = input("Ingrese su contraseña: ")
    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")
    correo = input("Ingrese su correo electronico: ")
    telefono = input("Ingrese su número de teléfono: ")
    
    # Guardamos los datos en el diccionario
    registros_datos[usuario] = {
        "contraseña": contraseña,
        "nombre": nombre,
        "apellido": apellido,
        "correo": correo,
        "telefono": telefono
    }
    
    print("Datos registrados exitosamente.")
    input("Presione Enter para continuar...")
    return registros_datos

def mostrar_registros():
    titulo = (
        '+' + '-' * 30 + '+' + '\n' + 
        '|   Generador de Contraseñas   |' + '\n' +
        '+' + '-' * 30 + '+' 
    )
    print(titulo)
    if not registros_datos:
        print("No hay registros de datos disponibles.")
    else:
        for usuario, datos in registros_datos.items():
            print(f"Usuario: {usuario}")
            print(f"Nombre: {datos[ 'telefono']}")
            print(f"Correo: {datos['correo']}")
            print(f"Teléfono: {datos['telefono']}")
            print("-" * 30)
            
    input ("Presione Enter para continuar...")
    
#cambio

