###################################
""" Ventana de Inicio de Sesion"""
###################################

""" Bloque de configuraciones """

# importar librerias
import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

# importar modulos
from modulo_resource_path import resource_path
#from modulo_sesion import iniciar_sesion
#from ventana_menuctk import ventana_principal

# temas y apariencia
ctk.set_appearance_mode("Dark")  # Modes: "System" (default), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (default), "green", "dark-blue"

# enlace o ruta de imagenes
logo = resource_path("static\\images\\Logo arkan pro.png")
icon = resource_path("static\\images\\Logo arkan oficial ico.ico")

#####################
# Crear ventana login
#####################
class ventana_principal(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestion Unico")
        self.iconbitmap(icon)
        self.geometry("1280x720+0+0")
        self.resizable(True, True)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # cargar imagen de logo
        self.logo_image = ctk.CTkImage(light_image=Image.open(logo), size=(300, 300))

        """ Bloque de widgets """

        # crear marco de ventana
        self.frame_login = ctk.CTkFrame(self, fg_color="#000000")
        self.frame_login.grid(row=0, column=0, padx=10, pady=(10), sticky="nsew")
        self.frame_login.grid_columnconfigure(0, weight=1)
        self.frame_login.grid_rowconfigure(0, weight=1)

        # crear widgets de entrada
        self.label_logo = ctk.CTkLabel(self.frame_login, 
                                image=self.logo_image, 
                                text="", 
                                font=ctk.CTkFont(family="verdana", size=20, weight="bold"), 
                                width=250, 
                                height=40)
        self.label_logo.grid(row=0, column=0, padx=10, pady=(10))
        
        # boton de inicio de sesion
        self.boton_login = ctk.CTkButton(self.frame_login, text="Iniciar Sesión")
        self.boton_login.grid(row=1, column=0, padx=10, pady=10)

        self.label_footer = ctk.CTkLabel(self, 
                                    text=f"Copyright © 2026 * Python Hack: by Arkan", 
                                    font=ctk.CTkFont(family="verdana", 
                                    size=10, 
                                    weight="bold"))
        self.label_footer.grid(row=1, column=0, padx=10, pady=10)
        # Vinculamos la tecla "Enter" o "Return" a la función que valida las credenciales.
        # Usamos un "wrapper" para manejar el objeto de evento que Tkinter pasa automáticamente
        # self.bind("<Return>", self.validar_credenciales_con_evento)

#######################################################
""" Bloque de inicializacion de la ventana de login """
#######################################################

if __name__ == "__main__":
    sgu = ventana_principal()
    sgu.mainloop()
    
#cambio