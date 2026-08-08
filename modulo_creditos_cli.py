##########################
""" Modulo de creditos """
##########################

# importamos modulos
from datetime import datetime
fecha_año = datetime.now().strftime("%Y")

# Definir función de créditos
def mostrar_creditos():
    año_actual = fecha_año
    python_hack = "William_03"

    print(
        f"Créditos © {año_actual}\nDesarrollado por:{python_hack}\nTodos los derechos reservados."
    )

#cambio

    