# Crear un entorno virtual
python -m venv .venv

Para activarlo en Windows
.venv\Scripts\Activate.ps1

Para desactivar un entorno virtual .venv
deactivate

Para eliminar una carpeta .venv
Remove-Item .venv -Recurse -Force

Para instalar las depencias y librerias de un archivo requirements
pip install -r requirements.txt

Para crear un archivo requirements.txt en el proyecto.
pip freeze > requirements.txt

Para instalar libreria para manejo de imagenes
pip install pillow

Para instalar libreria de MySQL
pip install mysql-connector-python 

variables de entorno
pip install dotenv

Validar las depencias instaladas
pip freeze

Crear archivo ejecutable .exe
pip install auto-py-to-exe

ejecutar interface grafica
auto-py-to-exe

signo de copyright
alt + 0169

# programación orientada a objetos (POO)
pip install customtkinter

# para istalar matplolib
pip install matplotlib

# === Configuracion  de Github === #
Para instalar git en windows ejecute el siguiente comando:
winget install --id Git.Git -e --source winget

# Configurar usuario y email
git config --global user.name "ElGuada90"
git config --global user.email "guadamuz1977@gmail.com"

verificar configuracion
git config 