import funciones as f

print("Bienvenido a 'Time Songs'.\n\nAquí podrás ver cuál es la duración total de todas las canciones .mp3 en una carpeta.\n\n('q' para salir)")

while True:
    entrada = input("Ingrese la ruta completa de la carpeta: ")

    if entrada.lower() == 'q':
        quit() # Termina el programa
    else:
        if f.existe_carpeta(entrada):
            carpeta = entrada
            break
        else:
            continue

canciones = f.obtener_canciones(carpeta)
duracion_total = f.duracion_total(carpeta, canciones)
duracion_formateada = f.convertir_segundos(duracion_total)

print(f"\nLa duración de todas sus canciones es: {duracion_formateada}")