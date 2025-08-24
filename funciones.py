import os
from mutagen.mp3 import MP3

def existe_carpeta(entrada):
    """
    Comprueba si existe la carpeta pasada por parámetros y devuelve True o False.\n
    Si no coincide, además se lo indica al usuario.
    """
    if os.path.exists(entrada): # Comprueba que exista la carpeta
        return True
    else:
        print(f"\nNo existe ninguna carpeta con el nombre {entrada}")
        return False

def obtener_canciones(carpeta):
    """
    Obtiene todos los archivos .mp3 en la carpeta pasada por parámetros.
    Devuelve una lista con los nombres de los archivos.
    """
    archivos = []

    for archivo in os.listdir(carpeta):
        if archivo.endswith(".mp3"):
            archivos.append(archivo)

    return archivos

def duracion_total(carpeta, canciones):
    """
    Calcula la duración total de todas las canciones.
    Devuelve la duración en segundos.
    """
    duracion_canciones = 0

    for cancion in canciones:
        try:
            directorio = f"{carpeta}/{cancion}"
            audio = MP3(directorio)
            duracion_canciones += audio.info.length
        except:
            print(f"No se encuentra el archivo {cancion}")

    return duracion_canciones

def convertir_segundos(segundos):
    """
    Convierte los segundos y los devuelve en formato hh:mm:ss.
    """
    segundos = int(segundos) # Se pasa a entero para que no haya problemas al convertir

    horas = segundos // 3600
    segundos = segundos % 3600 # Se restan los segundos

    minutos = segundos // 60
    segundos = segundos % 60 # Se restan los segundos

    return f"{horas}:{minutos}:{segundos}"