####################################
""" Ventana de Inicio de Sesión """
####################################

""" Bloque de configuraciones """

# Importar librerias
import customtkinter as ctk
from PIL import Image 
from tkinter import messagebox 





# temas y apariencia 
ctk.set_appearance_mode("Dark")  # Modes: "System" (default), "Dark", "Light"
ctk.set_default_color_theme("green") # Themes: "blue" (default), "green", "dark-blue"

# enlace o ruta de imagenes
logo = resource_path("static\\")

# definir función
def button_callback():
    print("Has dado click")
    
app = ctk.CTk()
app.geometry("400x150")

button = ctk.CTkButton(app, text="my button", command=button_callback)
button.pack(padx=20, pady=20)

app.mainloop()

#cambio