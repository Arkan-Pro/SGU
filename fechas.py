######################
"""Modulo de fechas"""
######################

# importamos libreria de python
from datetime import datetime, timedelta

# Seccion de formatos 
#ejemplos usando datetime.strftime

fecha = datetime.now()
# formato de feha generica 
# yy mm dd hh mm ss ms
#print(fecha)

# definir funcion de datetime

# Formato de fecha y hora de 24 horas
fecha_24 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#print(fecha_24)

# Formato de string para fecha y hora de 24 horas
fecha_24 = datetime.now().strftime("%Y-%B-%A %I:%M:%S")
#print(f'La fecha actual es: {fecha_24}')

# Formato de fecha y hora de 12 horas am y pm
fecha_12 = datetime.now().strftime("%Y-%m-%d %I:%M:%p")
#print(fecha_12)

# Formato de string para fecha y hora de 12 hoas am y pm
fecha_12 = datetime.now().strftime("%Y-%B-%d %I:%M:%p")
#print(f'La fecha actual es: {fecha_12}')

# Formato de año
año = datetime.now().strftime("%Y")
#print(año)

# Formato de string para año
año = datetime.now().strftime("%Y")
#print(f'El año actual es: {año}')

# Formato de mes
mes = datetime.now().strftime("%m")
#print(mes)

# Formato de string para mes
mes = datetime.now().strftime("%B")
#print(f'El mes acutal es: {mes}')


# Convertir cadenas a objetos datetime

cadena_fecha = "2023-10-27 14:30:00"
objeto_fecha = datetime.strptime(cadena_fecha,'%Y-%m-%d %H:%M:%S')
#print(f"cadena convertida a datetime:{objeto_fecha}")

cadena_fecha_2= "01/01/2024"
objeto_fecha_2= datetime.strptime(cadena_fecha_2, '%d/%m/%Y') 
#print(f"Otra cadena convertida: {objeto_fecha_2}")

#Libreria Timedelta
un_dia = timedelta(days=1)
ahora = datetime.now()
mañana_fecha = ahora + un_dia
mañana = mañana_fecha.strftime("%Y-%b-%d %I:%M:%p") 
#print(f'La fecha de mañana es: {mañana}')


#Restar horas
una_hora = timedelta(hours=1)
hace_una_hora = ahora - una_hora
#print(f"Hace una hora: {hace_una_hora}")

# Sumar multiples unidades
futuro = ahora + timedelta(days=7, hours=3, minutes=30)
#print(f"En un semana y un poco mas: {futuro}")

# Calcular la diferencia entre dos fechas
fecha_pasada = datetime(2025, 6, 15, 10, 0, 0)
diferencia = ahora - fecha_pasada
#print(f"Diferencia: {diferencia}")
#print(f"Dias de diferencia: {diferencia.days}")
#print(f"Segundos totales de diferencia: {diferencia.total_seconds()}")

# Calcular la edad de alguien
fecha_nacimiento_str = "2004-12-03"
fecha_nacimiento = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d')
hoy = datetime.now()

edad_delta = hoy - fecha_nacimiento
edad_en_años = edad_delta.days / 365.25 # Considera años
print(f"Edad aproximada: {int(edad_en_años)} años")

# Programar un evento para el proximo lunes:
hoy = date.today()
dias_para_lunes = (0 - hoy,weekday() + 7) % 7 #0 es Lunes
proximo_lunes = hoy + timedelta(days=dias_para_lunes)
print(f"el proximo lunes será: {proximo_lunes.strftime('%d de %B del %Y')}")

#cambio