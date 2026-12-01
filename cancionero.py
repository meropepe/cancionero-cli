import json
import os

ARCHIVO = "canciones.json"

def cargar_canciones():
    if not os.path.exists(ARCHIVO):
        return[]
    with open(ARCHIVO, "r", encoding="utf-8")as f:
        return json.load(f)

def guardar_canciones(canciones):
  with open(ARCHIVO, "w", encoding="utf-8") as f:
    json.dump(canciones, f, ensure_ascii=False, indent=2)

def menu():
  opcion = 0

  while opcion != 5:
    print("\n=== CANCIONERO DIGITAL ===")
    print("1. Listar canciones")
    print("2. Agregar canción")
    print("3. Modificar canción")
    print("4. Eliminar canción")
    print("5. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
      print("listaremos las canciones en lasegunda parte :D")
    elif opcion == 2:
      print("agregaremos canciones")
    elif opcion == 3:
      print("modificaremos una cancion mas adelante")
    elif opcion == 4:
      print("eliminaremos una cancion en la segunda parte")
    elif opcion == 5:
      print("saliendo")
    else:
      print("Opción no válida")

menu()