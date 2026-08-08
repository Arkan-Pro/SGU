
from modulo_limpiar_pantalla import limpiar_pantalla
from modulo_creditos_cli import mostrar_creditos 
from modulo_registros_datos_cli import registrar_datos, mostrar_registros
from modulo_generador_contraseñas import generar_contraseña 
from modulo_inicio_sesion_cli import inicio_sesion

def menu_principal():
    while True: 
        limpiar_pantalla()
        #Menu de opciones para el sistema de gestion único
        titulo = (
            '+' + '-' * 30 + '+' + '\n' + 
            '|   Sistema de Gestión Único   |' + '\n' +
            '+' + '-' * 30 + '+'
        )
        
        print(titulo)
        print(
            '\n' +
            '         Menu Principal         ' + '\n' +
            '+' + '-' * 30 + '+'
            )
        print("1. Generador de Contraseñas")
        print("2. Modulo | Registro de Datos")
        print("3. Modulo | Consultar Datos Registrados")
        print("4. Modulo | Inicio de Sesión")
        print("5. Salir del Sistema")
        print('-' + '-' * 30 + '-')

        opcion = input("selecione una opción (1-5): ")

        #condicinales para cada opcion del menú
        if opcion == "1": 
            limpiar_pantalla()
            generar_contraseña()
            print("Has seleccionado: Generador de Contraseñas")
            # Aqui puedes agregar la logica para el registro de datos
        elif opcion == "2": 
            limpiar_pantalla()
            registrar_datos()
            print("Has seleccionado: Registro de Datos")
            # Aqui puedes agregar la logica para el generador de contraseñas
        elif opcion == "3":
            limpiar_pantalla()
            mostrar_registros()
            print("Has seleccionado: Consultar Datos Registrados")
            # Aqui puedes agregar la logica para el inicio de sesión
        elif opcion == "4":
            limpiar_pantalla()
            inicio_sesion()
            print("Has seleccionado: Inicio de Sesión")
            # Aqui puedes agregar la logica para salir del sistema
        elif opcion == "5":
            limpiar_pantalla()
            print("Sesión cerrada. ¡Hasta Luego!")
            # Aqui puedes agregar la logica para salir del sistema
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción válida.")

            input("Presione Enter para continuar...")

    # derechos de autor
    mostrar_creditos()

if __name__ == "__main__":
    menu_principal()
    
#cambio