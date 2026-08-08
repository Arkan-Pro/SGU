###################################
""" Ventana de Index - Rediseñada """
###################################

import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

# Importar tus módulos
from modulo_resource_path import resource_path
from ventana_loginctk import VentanaLogin

# Temas y apariencia (Se integran con el estilo oscuro)
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

logo = resource_path("static\\images\\logo arkan pro.png")
icon = resource_path("static\\images\\Logo arkan oficial ico.ico")

class VentanaIndex(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestión Único")
        self.iconbitmap(icon)
        
        # Centrar la ventana 1280x720 en la pantalla
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (1280 // 2)
        y = (screen_height // 2) - (720 // 2)
        self.geometry(f"1280x720+{x}+{y}")
        self.resizable(True, True)
        
        # Configuración del grid principal (Fondo total)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Cargar imagen de logo (Tamaño optimizado para la tarjeta)
        self.logo_image = ctk.CTkImage(light_image=Image.open(logo), size=(280, 260))

        # =================================================================
        # TARJETA CENTRAL CONTENEDORA (El "Login Card" elegante)
        # =================================================================
        self.card_frame = ctk.CTkFrame(
            self, 
            corner_radius=20,          # Bordes muy redondeados modernos
            fg_color="#1e1e24",        # Gris oscuro azulado premium
            border_color="#2f2f38",    # Borde sutil para dar relieve
            border_width=2
        )
        # Colocamos la tarjeta en el centro exacto de la pantalla de 1280x720
        self.card_frame.grid(row=0, column=0, padx=40, pady=40, sticky="ns")
        self.card_frame.grid_columnconfigure(0, weight=1)

        # 1. Título de Bienvenida
        self.label_titulo = ctk.CTkLabel(
            self.card_frame,
            text="BIENVENIDO A ARKAN PRO",
            font=ctk.CTkFont(family="Segoe UI", size=26, weight="bold"),
            text_color="#ffffff"
        )
        self.label_titulo.grid(row=0, column=0, padx=50, pady=(40, 10))

        # 2. Subtítulo descriptivo
        self.label_subtitulo = ctk.CTkLabel(
            self.card_frame,
            text="Sistema de Gestión Único y Centralizado",
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color="#8a8a93"
        )
        self.label_subtitulo.grid(row=1, column=0, padx=50, pady=(0, 20))

        # 3. Logo del Sistema
        self.label_logo = ctk.CTkLabel(
            self.card_frame, 
            image=self.logo_image, 
            text=""
        )
        self.label_logo.grid(row=2, column=0, padx=50, pady=20)

        # 4. Botón de Iniciar Sesión Estilizado
        self.boton_login = ctk.CTkButton(
            self.card_frame,
            text="Iniciar Sesión",
            command=self.abrir_ventana_login,
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            height=45,
            width=280,
            corner_radius=10,
            fg_color="#1f538d",         # Color base azul tecnológico
            hover_color="#2a72c4"       # Color más brillante al pasar el mouse
        )
        self.boton_login.grid(row=3, column=0, padx=50, pady=(20, 40))

        # =================================================================
        # FOOTER (Fuera de la tarjeta, abajo del todo)
        # =================================================================
        self.label_footer = ctk.CTkLabel(
            self,
            text="Copyright © 2026 • Python Hack: by Arkan_03",
            font=ctk.CTkFont(family="Segoe UI", size=11),
            text_color="#555555"
        )
        self.label_footer.grid(row=1, column=0, padx=10, pady=15, sticky="s")

        # Vincular Enter
        self.bind("<Return>", self.abrir_ventana_login)

    def abrir_ventana_login(self, event=None):
        self.destroy()
        ventana_login = VentanaLogin()
        ventana_login.mainloop()

if __name__ == "__main__":
    sgu = VentanaIndex()
    sgu.mainloop()
    
#cambio