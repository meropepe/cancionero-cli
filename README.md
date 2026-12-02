# 🎵 Gestor de Cancionero CLI (`cancionero-cli`)

Aplicación de consola desarrollada en **Python** para organizar letras, tonos y estilos musicales en un catálogo local, diseñada como proyecto práctico para consolidar flujos de trabajo con **Git y GitHub**.

---

## 🎯 Objetivos del Proyecto

1. **Funcional:** Construir un gestor ligero en terminal capaz de listar, agregar, buscar y eliminar canciones almacenadas de forma persistente en formato JSON.
2. **Educativo (Git & GitHub):** Aplicar en un entorno real el ciclo de vida de control de versiones mediante ramas aisladas, fusiones limpias y corrección de historial.
3. **Regla de Colaboración con IA (Antigravity):** El código principal se escribe de forma manual ("mano de obra propia"). La asistencia se limita a revisión, depuración puntual y sugerencias bajo demanda, **sin ejecutar comandos de Git ni sobreescribir módulos completos automáticamente**.

---

## 🛠️ Stack Tecnológico y Características

* **Lenguaje principal:** Python 3.x (ejecución directa en consola / compatible con entornos estándar sin bloques `if __name__ == "__main__":` complejos).
* **Almacenamiento:** Archivo local `canciones.json` (sin bases de datos externas).
* **Librerías estándar utilizadas:**
  * `json` — Lectura y escritura persistente del catálogo.
  * `os` — Verificación de existencia de archivos en el sistema.
  * `sys` *(opcional)* — Manejo limpio de salida del programa.
* **Librerías externas:** Ninguna (cero dependencias de terceros para mantener el entorno portable).

### Funcionalidades Planificadas
- [ ] **Módulo Base:** Inicialización de `canciones.json` y menú principal en consola.
- [ ] **Agregar Canción:** Registro de título, ritmo/estilo, tonalidad y letra/acordes.
- [ ] **Listar Catálogo:** Visualización ordenada de canciones registradas.
- [ ] **Buscador / Filtro:** Búsqueda insensible a mayúsculas por título o estilo musical.
- [ ] **Eliminar Canción:** Borrado por identificador o coincidencia exacta.

---

## 🌿 Plan de Aprendizaje con Git y GitHub

Cada funcionalidad se desarrollará siguiendo este flujo estricto para practicar los comandos aprendidos:

| Fase | Acción en el Proyecto | Comandos Git a Aplicar |
| :--- | :--- | :--- |
| **1. Inicialización** | Crear estructura base (`cancionero.py`, `README.md`) | `git add`, `git commit`, `git log` |x
| **2. Corrección rápida** | Ajustar un detalle o mensaje en el último commit | `git add`, `git commit --amend` |x
| **3. Desarrollo modular** | Crear ramas por función (`feat/agregar`, `feat/buscar`, `feat/eliminar`) | `git switch -c`, `git branch` |X
| **4. Integración** | Unir cada rama terminada hacia `main` y limpiar ramas viejas | `git switch main`, `git merge`, `git branch -d` |
| **5. Limpieza** | Eliminar archivos temporales o de prueba del repositorio | `git rm`, `git commit` |

---

## 📂 Estructura del Repositorio

```text
cancionero-cli/
├── cancionero.py      # Lógica principal e interfaz de consola
├── canciones.json     # Base de datos local de canciones
└── README.md          # Documentación y reglas del proyecto