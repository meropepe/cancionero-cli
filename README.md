# 🎵 Cancionero CLI — Dojo Interactivo (`stash` & `rebase`)

Aplicación de consola en **Python** (`cancionero.py`) convertida en tu laboratorio práctico para dominar al 100 % el temario **Clases 38 a 46 + Cuestionario 4** junto a tu instructor IA (**Antigravity**).

---

## 🤝 Dinámica Interactiva (Alumno + Instructor)

1. **Mano de obra propia:** Tú editas `cancionero.py`, actualizas tus casillas `- [x]` aquí y ejecutas cada comando de Git en tu terminal.
2. **Instructor en vivo:** En cada misión te planteo el caso práctico en `cancionero-cli`, reviso la salida de tu consola y te hago **1 pregunta clave de examen** antes de desbloquear la siguiente misión.

---

## 📊 Tu Progreso por Temario

- **Base del proyecto:** `cancionero-cli` (`v1.0.0` completada ✅)
- **Temario activo:** Sección `Git stash` y `Git rebase`
  - [x] **Misión 1** *(Clases 38–39)* — Trabajo a medias + `list`, `pop` y `apply`
  - [x] **Misión 2** *(Clase 40)* — `stash`: Auto-merge y Conflictos
  - [ ] **Misión 3** *(Clase 41)* — `stash`: Avanzado (`push -m` / `save`, `-u`, `show`, `drop`, `clear`)
  - [ ] **Misión 4** *(Clases 42–43)* — Introducción a `rebase` y Actualizando ramas
  - [ ] **Misión 5** *(Clase 44)* — Rebase interactivo: `squash`
  - [ ] **Misión 6** *(Clase 45)* — Rebase interactivo: `reword`
  - [ ] **Misión 7** *(Clase 46)* — Rebase interactivo: `edit`
  - [ ] 🏆 **Jefe Final** — Simulacro oficial del **Cuestionario 4: Git stash y rebase**

---

## 🎒 Bloque 1: `git stash` (Clases 38 a 41)

### [x] Misión 1 — Trabajo a medias: `list`, `pop` y `apply` *(Clases 38–39)*
* **Qué vas a dominar:**
  * Guardar cambios sin terminar con `git stash` para dejar el *working tree* limpio.
  * Consultar la pila LIFO (`stash@{0}`, `stash@{1}`...) con `git stash list`.
  * Diferenciar en la práctica **`git stash apply`** (restaura los cambios y **conserva** el stash en la lista) vs. **`git stash pop`** (restaura los cambios y **elimina** el stash de la lista).
  * Recuperar un stash específico por su índice (`git stash apply stash@{1}`).

### [x] Misión 2 — Conflictos y Auto-merge en `stash` *(Clase 40)*
* **Qué vas a dominar:**
  * **Auto-merge:** Qué ocurre cuando recuperas un stash sobre un archivo que recibió nuevos commits en **otras líneas** (Git fusiona solo sin problemas).
  * **Conflicto al recuperar un stash:** Qué pasa cuando el commit nuevo y tu stash modificaron **la misma línea**.
  * **Detalle clave de examen:** Comprobar que cuando `git stash pop` produce un conflicto, Git **NO borra el stash de `git stash list`** automáticamente (debes resolver las marcas `<<<<<<<`, `=======`, `>>>>>>>` y limpiar el stash con `drop`).

### [x] Misión 3 — `git stash` Avanzado *(Clase 41)*
* **Qué vas a dominar:**
  * Nombrar tus stashes: `git stash push -m "mensaje"` *(y conocer su equivalente clásico `git stash save "mensaje"` que suele aparecer en cursos/cuestionarios)*.
  * Guardar archivos nuevos (*untracked*) con `git stash -u` (`--include-untracked`) y archivos ignorados con `git stash --all` (`-a`).
  * Inspeccionar contenido antes de aplicar: `git stash show` (resumen `--stat`) y `git stash show -p` (parche completo).
  * Limpieza selectiva y total: `git stash drop stash@{0}` y `git stash clear`.

---

## 🧬 Bloque 2: `git rebase` (Clases 42 a 46)

> ⚠️ **Regla de oro del Rebase (pregunta fija de cuestionario):** `rebase` reescribe commits creando **nuevos hashes**. Úsalo para ordenar tus commits locales o actualizar tu rama privada, pero **nunca** hagas rebase de commits públicos que otros compañeros ya descargaron.

### [ ] Misión 4 — Introducción a `rebase` y Actualizando ramas *(Clases 42–43)*
* **Qué vas a dominar:**
  * Entender la diferencia visual entre `merge` (bifurcación + commit de unión) y `rebase` (trasplantar tus commits encima de la punta de otra rama para lograr un **historial lineal**).
  * Estando en tu rama (`feat/modificar`), traer los últimos commits de `main` con `git rebase main`.
  * Manejar conflictos durante un rebase con `git add` + `git rebase --continue` (o cancelar todo con `git rebase --abort`).
  * Volver a `main` y hacer `git merge feat/modificar` logrando un *Fast-forward* limpio.

### [ ] Misión 5 — Rebase Interactivo: `squash` *(Clase 44)*
* **Qué vas a dominar:**
  * Abrir el editor interactivo con `git rebase -i HEAD~3` *(nota: en el listado interactivo el commit más antiguo aparece **arriba** y el más reciente **abajo**, al revés que en `git log`)*.
  * Usar `squash` (`s`) para **unir varios commits pequeños** en uno solo y redactar un mensaje combinado limpio *(y conocer `fixup` / `f`, que une descartando el mensaje secundario)*.

### [ ] Misión 6 — Rebase Interactivo: `reword` *(Clase 45)*
* **Qué vas a dominar:**
  * Usar `reword` (`r`) dentro de `git rebase -i HEAD~N` para **cambiar el mensaje de un commit antiguo** sin tocar su código (superando el límite de `git commit --amend`, que solo modifica el último commit).

### [ ] Misión 7 — Rebase Interactivo: `edit` *(Clase 46)*
* **Qué vas a dominar:**
  * Usar `edit` (`e`) en `git rebase -i HEAD~N` para **pausar el viaje en el tiempo** justo en un commit pasado.
  * Modificar el código de ese commit antiguo, aplicar `git add` + `git commit --amend` (o dividirlo en varios commits) y cerrar la cirugía con `git rebase --continue`.

---

## 🧠 Cuestionario Final (Simulacro Cuestionario 4)

Al marcar las 7 misiones con `[x]`, desbloqueas un **simulacro con las preguntas trampa clásicas** de `stash` y `rebase` para que vayas directo a sacar **100 %** en el Cuestionario 4 de tu curso.

---

## 🛟 Chuleta Rápida de Comandos

| Comando | Qué hace |
| :--- | :--- |
| `git stash` / `git stash push -m "msg"` | Guarda trabajo a medias (*tracked*) en `stash@{0}` *(clásico: `git stash save "msg"`)* |
| `git stash -u` / `git stash --all` | Incluye archivos nuevos *untracked* (`-u`) o incluso ignorados (`--all`) |
| `git stash list` / `git stash show -p` | Lista la pila de stashes / muestra los cambios exactos dentro del stash |
| `git stash apply` vs `git stash pop` | `apply` restaura **y conserva** en la lista; `pop` restaura **y borra** (salvo conflicto) |
| `git stash drop stash@{n}` / `clear` | Borra un stash puntual / borra **todos** los stashes sin confirmación |
| `git rebase main` | Mueve los commits de tu rama actual encima del último commit de `main` |
| `git rebase --continue` / `--abort` | Avanza tras resolver conflicto (`git add`) / cancela y revierte el rebase |
| `git rebase -i HEAD~N` | Abre modo interactivo (`pick`, `squash`, `reword`, `edit`, `drop`) sobre `N` commits |
