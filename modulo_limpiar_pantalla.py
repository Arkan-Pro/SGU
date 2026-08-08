#---------------------------------#
# Modulo para limpiar la pantalla #
#---------------------------------#

#Importar líbreria OS
import os

# Función para limpiar la pantalla
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')
    
#cambio