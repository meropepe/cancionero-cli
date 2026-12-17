# 🎵 Cancionero CLI — Dojo Interactivo de Git & GitHub

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Version](https://img.shields.io/badge/Release-v1.1.0-success)
![Autor](https://img.shields.io/badge/Autor-meropepe-blue?logo=github)
![Release](https://img.shields.io/github/v/release/meropepe/cancionero-cli)
![Last Commit](https://img.shields.io/github/last-commit/meropepe/cancionero-cli)
![Stars](https://img.shields.io/github/stars/meropepe/cancionero-cli?style=social)

Aplicación de consola en **Python** (`cancionero.py`) para gestionar un catálogo musical en JSON, y laboratorio práctico para dominar **Git y GitHub** junto a tu instructor IA (**Antigravity**).

---

## 📊 Tu Historial en el Dojo

- [x] 🌱 **Nivel 1 — Fundamentos Git + App CLI (`v1.0.0`):** `add`, `commit`, `--amend`, `branch`, `switch`, `merge`, `rm`, `tag`
- [x] 🧬 **Nivel 2 — `git stash` & `git rebase` (Clases 38–46):** Superado con **8/8 (100 %)** ✅
- [x] 🌐 **Nivel 3 (Activo) — GitHub, `remote`, `push` & `pull` (Clases 51–62 + Cuestionario 5)**

---

## 🌐 Misiones del Nivel 3 (Clases 51 a 62)

### [ ] Misión 1 — Subir tu repositorio a GitHub y GitHub CLI *(Clases 51–52)*
* **Qué vas a dominar:**
  * Crear un repositorio vacío en GitHub *(importante: **sin** marcar README, `.gitignore` ni licencia al crearlo, porque ya los tienes en tu PC)*.
  * Vincular tu repositorio local con el servidor: `git remote add origin <URL>` y verificarlo con `git remote -v`.
  * Subir tu rama principal dejándola enlazada (*upstream*): `git push -u origin main`.
  * Conocer **GitHub CLI (`gh`)**: autenticar (`gh auth login`) y crear/subir repositorios directo desde consola (`gh repo create`).

### [ ] Misión 2 — Tags y Releases Oficiales en GitHub *(Clases 53–54)*
* **Qué vas a dominar:**
  * Comprobar que `git push` normal **no** sube los tags locales.
  * Subir un tag puntual (`git push origin v1.0.0`) o todos juntos (`git push --tags`).
  * Borrar un tag en GitHub si te equivocaste (`git push origin --delete <tag>`).
  * Crear un **Release oficial** en GitHub a partir de un tag (`v1.1.0`), con notas de versión y archivos descargables (*assets*).

### [ ] Misión 3 — Perfil de GitHub y Escudos Dinámicos con Shields.io *(Clases 55–56)*
* **Qué vas a dominar:**
  * El "secreto" del **Perfil de GitHub**: crear un repositorio público que se llame **exactamente igual que tu nombre de usuario** (`tu-usuario/tu-usuario`) para que su `README.md` sea tu carta de presentación pública.
  * Crear medallas/escudos dinámicos con **[shields.io](https://shields.io/)** (`https://img.shields.io/badge/Etiqueta-Mensaje-Color?logo=...` o dinámicos de stars/release de tu repo) e insertarlos en este `README.md` y en tu perfil.

### [ ] Misión 4 — `git pull`, Estrategia de Reconciliación y `git clone` *(Clases 57–59)*
* **Qué vas a dominar:**
  * Editar un archivo desde la web de GitHub (simulando el commit de un compañero) y descargarlo a tu PC con `git pull`.
  * Entender el famoso aviso **`Pulling without reconcile strategy`** cuando hay ramas divergentes y sus 3 configuraciones:
    * `git config pull.rebase false` *(usa **merge** por defecto)*
    * `git config pull.rebase true` *(usa **rebase** por defecto)*
    * `git config pull.ff only` *(solo acepta **fast-forward**)*
  * Clonar un repositorio existente con `git clone <URL>` (y ver cómo configura `origin` automáticamente).

### [ ] Misión 5 — Conflicto de Fast-Forward (FF) + `git pull --rebase` *(Clases 60–61)*
* **Qué vas a dominar:**
  * **Causar rechazo de Fast-Forward:** hacer un commit en GitHub web y otro commit distinto en tu PC (en líneas o archivos diferentes). Ver por qué `git push` es rechazado (`fetch first` / `non-fast-forward`).
  * **Resolverlo limpio con `git pull --rebase`:** descargar el commit de GitHub y colocar tu commit local **encima** en línea recta (evitando el commit extra `Merge branch 'main' of...`), seguido de `git push`.

### [ ] Misión 6 — Tarea Final: Resolver Conflicto Real con `git pull --rebase` *(Clase 62)*
* **Qué vas a dominar:**
  * Editar **exactamente la misma línea** en GitHub web y en tu PC.
  * Ejecutar `git pull --rebase` → salta `CONFLICT`.
  * Limpiar las marcas `<<<<<<<`, `=======`, `>>>>>>>` en el editor, guardar, ejecutar `git add <archivo>` + `git rebase --continue` *(¡nunca `git commit`!)* y subir la historia recta con `git push`.

### [ ] 🏆 Jefe Final — Simulacro del Cuestionario 5 (`GitHub, remote, push & pull`)

---

## 🛟 Chuleta Rápida del Nivel 3

| Comando | Qué hace |
| :--- | :--- |
| `git remote -v` | Muestra las URLs remotas (`fetch` y `push`) configuradas |
| `git remote add origin <URL>` | Conecta tu repo local con GitHub bajo el alias `origin` |
| `git remote set-url origin <URL>` | Corrige la URL de `origin` si te equivocaste al copiarla |
| `git push -u origin main` | Sube `main` y deja configurado el *upstream* para futuros `git push` |
| `git push --tags` | Sube todos tus tags locales a GitHub |
| `git pull` | Trae cambios de GitHub y los integra (`git fetch` + `git merge`) |
| `git pull --rebase` | Trae cambios de GitHub y pone tus commits locales **encima** (`fetch` + `rebase`) |
| `git clone <URL>` | Descarga un repositorio completo desde GitHub con `origin` ya listo |
