import json
import os

ARCHIVO = "canciones.json"


def cargar_canciones():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def guardar_canciones(canciones):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(canciones, f, ensure_ascii=False, indent=2)


def agregar_cancion(canciones):
    print("\n--- AGREGAR CANCIÓN ---")
    titulo = input("Título: ").strip()
    if not titulo:
        print("El título no puede estar vacío.")
        return

    artista = input("Artista / Grupo: ").strip()
    tono = input("Tono / Acordes (opcional): ").strip()
    letra = input("Letra o notas: ").strip()

    nueva_cancion = {
        "titulo": titulo,
        "artista": artista,
        "tono": tono,
        "letra": letra
    }

    canciones.append(nueva_cancion)
    guardar_canciones(canciones)
    print(f"Canción '{titulo}' guardada correctamente.")


def menu():
    canciones = cargar_canciones()
    opcion = 0

    while opcion != 5:
        print("\n=== CANCIONERO DIGITAL ===")
        print("1. Listar canciones")
        print("2. Agregar canción")
        print("3. Modificar canción")
        print("4. Eliminar canción")
        print("5. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Ingresa un número válido.")
            continue

        if opcion == 1:
            print("listaremos las canciones en la segunda parte :D")
        elif opcion == 2:
            agregar_cancion(canciones)
        elif opcion == 3:
            print("modificaremos una cancion mas adelante")
        elif opcion == 4:
            print("eliminaremos una cancion en la segunda parte")
        elif opcion == 5:
            print("saliendo")
        else:
            print("Opción no válida")


menu()