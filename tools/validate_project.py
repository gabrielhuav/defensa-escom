"""Checks the Godot project before a pull request reaches main.

Run from the repo root: python tools/validate_project.py
It fails (exit 1) when:
  - a text file of the game (.tscn, .tres, .gd, .godot, .cfg, .import) has CR
    line endings: Godot draws CRLF inside multi-line strings as a double break;
  - a static res:// path in a scene, resource, script or project.godot does
    not exist in the repo;
  - export_presets.cfg loses the Play package, has a non-numeric version code,
    asks for a permission other than VIBRATE or keeps a keystore password;
  - a signing key or key properties file is tracked by git.
"""
import re
import subprocess
import sys
from pathlib import Path

PACKAGE = "ovh.gabrielhuav.defensaescom"
TEXT_EXT = (".tscn", ".tres", ".gd", ".godot", ".cfg", ".import")
KEY_FILES = re.compile(r"(\.jks|\.keystore|\.p12|\.pepk|(^|/)keystore\.properties)$")
RES_PATH = re.compile(r'"(res://[^"%]+)"')


def tracked_files():
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True)
    return [line for line in out.stdout.splitlines() if line]


def main() -> int:
    files = tracked_files()
    tracked = set(files)
    errors = []

    for f in files:
        if KEY_FILES.search(f):
            errors.append(f"{f}: archivo de firma en git (debe quedarse fuera del repo)")

    for f in files:
        if not f.endswith(TEXT_EXT) or not Path(f).exists():
            continue
        data = Path(f).read_bytes()
        if b"\r" in data:
            errors.append(f"{f}: tiene fines de línea CRLF (usa LF)")
        if f.endswith((".tscn", ".tres", ".gd", ".godot")):
            text = data.decode("utf-8", errors="replace")
            for path in RES_PATH.findall(text):
                rel = path[len("res://"):]
                if rel and rel not in tracked and not any(t.startswith(rel.rstrip("/") + "/") for t in tracked):
                    errors.append(f"{f}: no existe {path}")

    preset = Path("export_presets.cfg")
    if preset.exists():
        cfg = preset.read_text(encoding="utf-8")
        if f'package/unique_name="{PACKAGE}"' not in cfg:
            errors.append(f"export_presets.cfg: el paquete debe ser {PACKAGE}")
        code = re.search(r"^version/code=(.*)$", cfg, re.M)
        if not code or not code.group(1).strip().isdigit():
            errors.append("export_presets.cfg: version/code debe ser un número")
        for perm in re.findall(r"^permissions/([a-z_]+)=true$", cfg, re.M):
            if perm != "vibrate":
                errors.append(f"export_presets.cfg: permiso nuevo «{perm}» (revisa privacidad y Seguridad de los datos en Play)")
        for key in re.findall(r'^keystore/\w*password="(.+)"$', cfg, re.M):
            errors.append("export_presets.cfg: tiene una contraseña de llave escrita")

    if errors:
        print("Problemas encontrados:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: {len(files)} archivos revisados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
