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


def listar_canciones(canciones):
    if not canciones:
        print("No hay canciones registradas todavía.")
        return
    print("\n--- LISTA DE CANCIONES ---")
    for i, c in enumerate(canciones, start=1):
        tono = f" | Tono: {c['tono']}" if c.get("tono") else ""
        print(f"{i}. {c['titulo']} - {c['artista']}{tono}")


def buscar_cancion(canciones):
    print("\n--- BUSCAR CANCIÓN ---")
    if not canciones:
        print("No hay canciones registradas para buscar.")
        return

    termino = input("Buscar por título o artista: ").strip().casefold()
    if not termino:
        print("Ingresa un texto para buscar.")
        return

    resultados = [
        c for c in canciones
        if termino in c["titulo"].casefold() or termino in c["artista"].casefold()
    ]

    if not resultados:
        print("No se encontraron coincidencias.")
        return

    print(f"\nSe encontraron {len(resultados)} coincidencia(s):")
    for i, c in enumerate(resultados, start=1):
        print(f"\n[{i}] {c['titulo']} - {c['artista']}")
        if c.get("tono"):
            print(f"    Tono/Acordes: {c['tono']}")
        if c.get("letra"):
            print(f"    Letra/Notas: {c['letra']}")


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

def eliminar_cancion(canciones):
    print("\n--- ELIMINAR CANCIÓN ---")
    if not canciones:
        print("No hay canciones registradas para eliminar.")
        return

    listar_canciones(canciones)

    try:
        indice = int(input("\nNúmero de la canción a eliminar (0 para cancelar): "))
    except ValueError:
        print("Ingresa un número válido.")
        return

    if indice == 0:
        print("Operación cancelada.")
        return

    if 1 <= indice <= len(canciones):
        cancion = canciones[indice - 1]
        confirmar = input(f"¿Seguro que quieres eliminar '{cancion['titulo']}'? (s/n): ").strip().casefold()
        if confirmar == "s":
            eliminada = canciones.pop(indice - 1)
            guardar_canciones(canciones)
            print(f"Canción '{eliminada['titulo']}' eliminada correctamente.")
        else:
            print("Eliminación cancelada.")
    else:
        print("Número fuera de rango.")

        
def menu():
    canciones = cargar_canciones()
    opcion = 0

    while opcion != 6:
        print("\n=== CANCIONERO DIGITAL ===")
        print("1. Listar canciones")
        print("2. Buscar canción")
        print("3. Agregar canción")
        print("4. Modificar canción")
        print("5. Eliminar canción")
        print("6. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Ingresa un número válido.")
            continue

        if opcion == 1:
            listar_canciones(canciones)
        elif opcion == 2:
            buscar_cancion(canciones)
        elif opcion == 3:
            agregar_cancion(canciones)
        elif opcion == 4:
            print("modificaremos una cancion mas adelante")
        elif opcion == 5:
            print("eliminaremos una cancion mas adelante")
        elif opcion == 6:
            print("Saliendo...")
        else:
            print("Opción no válida")


menu()