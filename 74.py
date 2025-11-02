import os

carpeta = input("Ingresa el nombre o ruta de la carpeta: ")

if os.path.isdir(carpeta):
   
    archivos = os.listdir(carpeta)

    archivos_csv = [archivo for archivo in archivos if archivo.lower().endswith('.csv')]

    archivos_csv.sort()

    if archivos_csv:
        print("\nArchivos .csv encontrados:")
        for archivo in archivos_csv:
            print(archivo)
    else:
        print("\nNo se encontraron archivos .csv en la carpeta.")
else:
    print("La carpeta no existe o la ruta es incorrecta.")
