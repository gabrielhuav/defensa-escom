# AGENTS.md · Guía para IAs (Claude, Codex, ChatGPT) en el fork de Defensa ESCOM

Este repositorio es el **fork del profesor** (`gabrielhuav/defensa-escom`, remoto `origin`) del proyecto de los alumnos (`Julio-Olascoaga/defensa-escom`, remoto `upstream`). El juego está hecho en Godot 4.7, con GDScript. El `README.md` describe el juego y el código y es de los alumnos; este archivo cubre solo lo propio del fork: la publicación en Google Play y cómo mantener al día los dos repos.

## Estado de la publicación (actualizado el 17 de diciembre de 2026)

- **Google Play, prueba cerrada en curso.** La pista es «Prueba cerrada - Alpha», con la versión **1.6 (versionCode 8)**, publicada el 12 de diciembre de 2026. Los verificadores se administran con listas de correo.
- La cuenta es la personal **gabrielhuav** (ID de desarrollador 7500976678857575574). La app se llama **Defensa ESCOM**, con paquete **`ovh.gabrielhuav.defensaescom`** e ID de app 4976115946792833497. Producción sigue inactiva.
- **Requisito para producción:** al menos 12 verificadores inscritos durante 14 días seguidos. El 17 de diciembre había 12 verificadores y 2 días cumplidos; si nadie se sale, se puede pedir acceso a producción a partir del 29 de diciembre. Si bajan de 12, el conteo vuelve a empezar.
- Enlace para unirse a la prueba: https://play.google.com/apps/testing/ovh.gabrielhuav.defensaescom
- Ficha: https://play.google.com/store/apps/details?id=ovh.gabrielhuav.defensaescom
- Política de privacidad y sitio, en la rama `gh-pages` del fork: https://gabrielhuav.github.io/defensa-escom/privacidad/
- Declaraciones en Play: sin anuncios, no recopila datos, solo permiso VIBRATE, público de 16 años en adelante, IARC PEGI 3 / ESRB Todos.

## Reglas para trabajar aquí

- **`main` solo cambia mediante pull request.** El ruleset «main - PR y aprobacion del propietario» lo exige:
  - aprobación de Gabriel como dueño (`.github/CODEOWNERS`);
  - conversaciones resueltas;
  - los checks `project-integrity` y `godot-import` del workflow `PR Quality Gate` en verde;
  - sin borrar la rama ni hacer push forzado.
  Trabaja en una rama (`feature/…`, `fix/…`, `sync/upstream-…`), haz push de esa rama y abre el PR contra `main` del fork. No fusiones un PR sin que Gabriel lo diga.
- Antes de abrir un PR, corre `python tools/validate_project.py`.

- Gabriel inicia sesión y escribe todas las contraseñas. No escribas, pidas ni muestres secretos, y no abras archivos que los contengan.
- Pide su confirmación justo antes de enviar a revisión, publicar, aceptar acuerdos, abrir un PR en el repo de los alumnos o cambiar de cuenta.
- Haz los commits a nombre de Gabriel y **sin coautoría de IA**.
- No muestres correos de alumnos: no abras las listas de verificadores.
- Cada AAB nuevo necesita un `version/code` **mayor que el último subido (8)**. Súbelo en `export_presets.cfg` antes de compilar.

## Qué es solo del fork y qué viene de los alumnos

Estos archivos son solo del fork y no deben ir al repo de los alumnos:
- `export_presets.cfg`: preset Android AAB con el paquete `ovh.gabrielhuav.defensaescom`, target SDK 36 y solo VIBRATE. Los alumnos no lo suben a su repo, porque el suyo usa su propio paquete.
- `tools/android/export-aab.ps1`: exporta en release y firma con la llave de Gabriel, `%USERPROFILE%\.android\keystores\defensa-escom-upload.jks`, alias `upload-defensa-escom`. La llave y su respaldo están fuera del repo.
- El botón «Política de privacidad» en Créditos (`scenes/ui/credits.tscn`, `scripts/ui/credits.gd`), que apunta a la política de Gabriel.
- `art/icon/icon_adaptive_*.png`: las capas del ícono adaptativo.
- Este `AGENTS.md`.

En cambio, la línea del `README.md` que dice «Android preset (not in the repo) … version/code 7» describe la configuración de los alumnos, no la del fork.

Estos cambios conviene proponerlos a los alumnos con un PR, pidiendo antes permiso a Gabriel:
- La carga de la campaña en `_enter_tree()` de `scripts/autoload/game_session.gd` (commit `b4832d5`). Corrige un fallo en el paquete de Android.
- Las entradas de llaves en `.gitignore` y un `.gitattributes` con `* text=auto eol=lf`.

## Mantener los dos repos al día

1. **Traer lo de los alumnos**, también mediante PR:
   ```
   git fetch upstream
   git switch -c sync/upstream-AAAA-MM-DD origin/main
   git merge upstream/main
   git push -u origin sync/upstream-AAAA-MM-DD
   ```
   Después abre el PR contra `main` del fork.
   Hasta hoy, el `main` de los alumnos está completo dentro del fork; su último cambio es del 12 de noviembre (v1.6 y el desbloqueo de prueba).
2. **Después de cada merge**, revisa que ningún `.tscn`, `.tres` o `.gd` tenga `\r`. En Windows con `core.autocrlf=true`, Godot dibuja el CRLF de los textos como doble salto de línea; la copia de Gabriel tiene `* text=auto eol=lf` en `.git/info/attributes`. Luego corre `godot --headless --path . --import`.
3. **Si hay contenido nuevo**, revisa si cambia la ficha de Play, las capturas, la privacidad o las respuestas del cuestionario IARC antes de compilar otro AAB.
4. **Lleva al repo de los alumnos** solo los arreglos generales, con un PR, nunca con push directo.

## Compilar un AAB

```
powershell -ExecutionPolicy Bypass -File tools\android\export-aab.ps1
```
Pide la contraseña de la llave y deja el AAB en `C:\dev\defensa-escom-builds\`. Antes de subirlo, verifica el paquete, el `versionCode`, que esté firmado (`keytool -printcert -jarfile <aab>`) y que los permisos sean solo VIBRATE.

## Pendiente conocido

- Confirmar por escrito que el Director autoriza usar su caricatura («Her Mosso», `art/director/`). Los alumnos lo anotaron en `docs/tech-note-v1.3.md`.
- El arte de los 8 personajes del Segundo semestre es provisional. Cuando llegue el definitivo, revisa la clasificación IARC; por ejemplo, si «La Profesora del Proyecto Final» se dibuja como persona, cambian las respuestas.
- Más historial de publicaciones de la cuenta: `C:\Users\gabri\Downloads\1151055 Administracion\README_PARA_IAS_PUBLICACION_GOOGLE_PLAY.md`.
