###################################
""" Ventana de Inicio de Sesion"""
###################################

""" Bloque de configuraciones """

import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

# importar modulos (asegúrate de que los nombres coincidan exactamente)
from modulo_resource_path import resource_path
from modulo_sesion import iniciar_sesion
from ventana_menuctk import VentanaMenuPrincipal

# temas y apariencia
ctk.set_appearance_mode("Dark")  
ctk.set_default_color_theme("blue")  

# enlace o ruta de imagenes
logo = resource_path("static\\images\\Logo arkan pro.png")
icon = resource_path("static\\images\\Logo arkan oficial ico.ico")

#####################
# Crear ventana login
#####################
class VentanaLogin(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestion Unico")
        self.iconbitmap(icon)
        self.geometry("1280x720")
        self.resizable(True, True)
        
        # Configuración del grid principal (2 Columnas: Panel lateral y Formulario)
        self.grid_columnconfigure(0, weight=1, minsize=450) # Panel decorativo
        self.grid_columnconfigure(1, weight=1, minsize=500) # Contenedor de Login
        self.grid_rowconfigure(0, weight=1)

        # Cargar imagen de logo mas nítida y grande
        self.logo_image = ctk.CTkImage(light_image=Image.open(logo), dark_image=Image.open(logo), size=(180, 180))

        # Variables Globales
        self.intentos = 0
        self.max_intentos = 3

        """ Bloque de widgets """

        # 1. PANEL LATERAL DE BIENVENIDA (Izquierda)
        self.frame_lateral = ctk.CTkFrame(self, fg_color="#1a1a1a", corner_radius=0)
        self.frame_lateral.grid(row=0, column=0, sticky="nsew")
        self.frame_lateral.grid_columnconfigure(0, weight=1)
        self.frame_lateral.grid_rowconfigure((0,1,2), weight=1)

        self.lbl_bienvenida = ctk.CTkLabel(
            self.frame_lateral, 
            text="ARKAN PRO\n__", 
            font=ctk.CTkFont(family="sans-serif", size=32, weight="bold"),
            text_color="#1f538d"
        )
        self.lbl_bienvenida.grid(row=1, column=0, padx=20, pady=10)

        self.lbl_subtexto = ctk.CTkLabel(
            self.frame_lateral, 
            text="Bienvenido al Sistema de Gestión Único.\nOptimiza tu flujo de trabajo de forma segura.", 
            font=ctk.CTkFont(family="sans-serif", size=14),
            text_color="#8a8a8a"
        )
        self.lbl_subtexto.grid(row=1, column=0, padx=20, pady=(120, 0))


        # 2. PANEL CENTRAL/DERECHO (Donde flota el formulario)
        self.frame_derecho = ctk.CTkFrame(self, fg_color="#111111", corner_radius=0)
        self.frame_derecho.grid(row=0, column=1, sticky="nsew")
        self.frame_derecho.grid_columnconfigure(0, weight=1)
        self.frame_derecho.grid_rowconfigure(0, weight=1)

        # Contenedor del Formulario (Tarjeta flotante centrada)
        self.card_login = ctk.CTkFrame(self.frame_derecho, fg_color="#1e1e1e", corner_radius=15, width=400)
        self.card_login.grid(row=0, column=0, padx=40, pady=40, sticky="ns")
        self.card_login.grid_columnconfigure(0, weight=1)

        # --- Elementos dentro de la tarjeta ---
        
        # Logo
        self.label_logo = ctk.CTkLabel(self.card_login, image=self.logo_image, text="")
        self.label_logo.grid(row=0, column=0, padx=20, pady=(40, 10))

        # Título
        self.label_titulo = ctk.CTkLabel(
            self.card_login, 
            text="Inicio de Sesión", 
            font=ctk.CTkFont(family="sans-serif", size=24, weight="bold")
        )
        self.label_titulo.grid(row=1, column=0, padx=20, pady=(0, 20))

        # Entrada de Usuario
        self.entrada_usuario = ctk.CTkEntry(
            self.card_login, 
            placeholder_text="Nombre de usuario", 
            width=300, 
            height=45,
            border_width=1,
            corner_radius=8
        )
        self.entrada_usuario.grid(row=2, column=0, padx=40, pady=10)

        # Entrada de Contraseña
        self.entrada_contraseña = ctk.CTkEntry(
            self.card_login, 
            placeholder_text="Contraseña", 
            show="*", 
            width=300, 
            height=45,
            border_width=1,
            corner_radius=8
        )
        self.entrada_contraseña.grid(row=3, column=0, padx=40, pady=10)

        # Checkbox Mostrar Contraseña (alineado un poco a la izquierda de la tarjeta)
        self.checkbox_var = ctk.StringVar(value="off")
        self.checkbox_recordar = ctk.CTkCheckBox(
            self.card_login, 
            text="Mostrar Contraseña", 
            font=ctk.CTkFont(family="sans-serif", size=12), 
            command=self.mostrar_password,  
            variable=self.checkbox_var, 
            onvalue="on", 
            offvalue="off"
        )
        self.checkbox_recordar.grid(row=4, column=0, padx=40, pady=15, sticky="w")

        # Botón Iniciar Sesión (Estilo llamativo con hover)
        self.boton_login = ctk.CTkButton(
            self.card_login, 
            text="Ingresar al Sistema", 
            font=ctk.CTkFont(family="sans-serif", size=14, weight="bold"),
            width=300, 
            height=45,
            corner_radius=8,
            command=self.validar_credenciales
        )
        self.boton_login.grid(row=5, column=0, padx=40, pady=(10, 40))

        # Footer (Ubicado abajo en el panel derecho de manera sutil)
        self.label_footer = ctk.CTkLabel(
            self.frame_derecho, 
            text="Copyright © 2026 • Python Hack: by Arkan", 
            font=ctk.CTkFont(family="sans-serif", size=11),
            text_color="#555555"
        )
        self.label_footer.grid(row=0, column=0, padx=10, pady=20, sticky="s")

        # Vincular tecla Enter
        self.bind("<Return>", self.validar_credenciales_con_evento)

    ###########################
    """ Bloque de funciones """
    ###########################

    def mostrar_password(self):
        if self.checkbox_var.get() == "on":
            self.entrada_contraseña.configure(show="")
        else:
            self.entrada_contraseña.configure(show="*")

    def bd_container(self):
        self.usuarios = ['sgu01', 'sgu02', 'sgu03']
        self.contraseñas = ['su12345_', 'ad12345*', 'u12345#']
        self.roles = ['SuperUser', 'admin', 'user']
        return self.usuarios, self.contraseñas, self.roles

    def validar_credenciales_con_evento(self, event=None):
        self.validar_credenciales()

    def validar_credenciales(self):
        usuarios, contraseñas, roles = self.bd_container()

        usuario = self.entrada_usuario.get().lower()
        # Ojo: Si tus contraseñas reales tienen mayúsculas o caracteres especiales, 
        # usar .lower() aquí podría romper tu validación. Lo dejo como lo tenías.
        contraseña = self.entrada_contraseña.get() 

        sesion_exitosa = iniciar_sesion(usuarios, contraseñas, roles, usuario, contraseña)

        if sesion_exitosa:
            rol = sesion_exitosa if isinstance(sesion_exitosa, str) else "Rol no definido"
            messagebox.showinfo("Inicio de Sesión", f"Bienvenido Usuario: {usuario}\nRol: {rol}")
            
            self.entrada_usuario.delete(0, 'end')
            self.entrada_contraseña.delete(0, 'end')
            
            self.destroy()  
            self.abrir_ventana_menuctk(usuario, rol)
        else:
            self.intentos += 1
            if self.intentos >= self.max_intentos:
                messagebox.showerror("Inicio de Sesión", "Máximo de intentos alcanzado")
                self.destroy()  
            else:
                messagebox.showerror("Inicio de Sesión", "Usuario o contraseña incorrectos")
                self.entrada_contraseña.delete(0, 'end')
                
    """Funcion para abrir la ventana menu"""
    def abrir_ventana_menuctk(self, usuario, rol):
        ventana_menu = VentanaMenuPrincipal(usuario=usuario, rol=rol)
        ventana_menu.mainloop()

if __name__ == "__main__":
    sgu = VentanaLogin()
    sgu.mainloop()
    
#cambio