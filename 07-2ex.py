ruta1 = input("Ingrese la ruta del archivo origen: ")
ruta2 = input("Ingrese la ruta del archivo destino: ")

try:
  with open(ruta1, "rb") as f1:
    contenido = f1.read()
    with open(ruta2, "wb") as f2:
      f2.write(contenido)
  print("Archivo copiado exitosamente.")
except FileNotFoundError:
  print("Error: El archivo origen no existe.")
except Exception as e:
  print("Ocurrió un error:", e)