#!/bin/bash
# Baut das macOS-Bündel »JamMan Card Tool.app« als universal2-Hülle.
#
# Anlaß 12.12.2026: In der Menüleiste stand »Python«. Das Shell-Bündel kann das
# nicht ändern (gemessen: ein umbenanntes Python-Binary zeigt weiter »Python«,
# weil das Framework bei GUI-Programmen über Python.app neu startet). Nur ein
# Bündel, das den Code selbst ausführt, trägt seinen Namen — und den Code
# trotzdem von außen lädt, damit Updates weiter nur Dateien ersetzen.
#
# Warum universal2: Das alte Shell-Bündel lief auf Intel und Apple Silicon, weil
# es den Python des Nutzers benutzte. Eine eingefrorene Hülle ist architektur-
# gebunden; für EIN DMG müssen beide Architekturen hinein. Dafür wird der
# universal2-Python von python.org ohne Installation (pkgutil --expand-full)
# benutzt; seine absoluten Pfade (/Library/Frameworks/...) werden auf
# @loader_path umgeschrieben. Kein sudo, keine Installation.
#
# Aufruf: tools/baue_mac_huelle.sh [Zielordner]
# Ergebnis: <Ziel>/JamMan Card Tool.app
# Zwischenspeicher: $JAMMAN_HUELLE_CACHE (Vorgabe /tmp/jamman-huelle)
set -euo pipefail

HIER=$(cd "$(dirname "$0")/.." && pwd)
ZIEL=${1:-$HIER/bau}
CACHE=${JAMMAN_HUELLE_CACHE:-/tmp/jamman-huelle}
PYVER=3.12.7
PKG_URL="https://www.python.org/ftp/python/$PYVER/python-$PYVER-macos11.pkg"
FRAMEWORK="$CACHE/python/Python.framework/Versions/3.12"
PY="$FRAMEWORK/bin/python3.12"
PKGS="$CACHE/pkgs"

FASSUNG=$(python3 - "$HIER/.jamman/jamman.py" <<'PY'
import re, sys, pathlib
t = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
print(re.search(r'FASSUNG = "([0-9.]+)', t).group(1))
PY
)
echo "Fassung: $FASSUNG"
mkdir -p "$CACHE" "$ZIEL"

# ---------- 1. universal2-Python bereitstellen (ohne sudo) ----------
if [ ! -x "$PY" ]; then
    echo "Lade Python $PYVER (universal2) …"
    curl -sSL -o "$CACHE/python.pkg" "$PKG_URL"
    rm -rf "$CACHE/entpackt"
    pkgutil --expand-full "$CACHE/python.pkg" "$CACHE/entpackt"
    mkdir -p "$CACHE/python"
    mv "$CACHE/entpackt/Python_Framework.pkg/Payload" "$CACHE/python/Python.framework"
    rm -rf "$CACHE/entpackt" "$CACHE/python.pkg"

    # Absolute Pfade (/Library/Frameworks/…) auf @loader_path umschreiben —
    # sonst findet der Python seine eigene Bibliothek und Tcl/Tk nicht.
    PYBIN="$FRAMEWORK/bin/python3.12"
    install_name_tool -change "/Library/Frameworks/Python.framework/Versions/3.12/Python" \
        @loader_path/../Python "$PYBIN"
    codesign -f -s - "$PYBIN"
    PAPP="$FRAMEWORK/Resources/Python.app/Contents/MacOS/Python"
    install_name_tool -change "/Library/Frameworks/Python.framework/Versions/3.12/Python" \
        @loader_path/../../../../Python "$PAPP"
    codesign -f -s - "$PAPP"
    for f in "$FRAMEWORK"/lib/python3.12/lib-dynload/*.so; do
        deps=$(otool -L "$f" 2>/dev/null | awk '/\/Library\/Frameworks\/Python.framework\/Versions\/3.12\/lib\//{print $1}')
        for d in $deps; do
            install_name_tool -change "$d" "@loader_path/../../$(basename "$d")" "$f" 2>/dev/null || true
        done
        codesign -f -s - "$f" 2>/dev/null || true
    done
    for f in "$FRAMEWORK"/lib/*.dylib; do
        deps=$(otool -L "$f" 2>/dev/null | awk '/\/Library\/Frameworks\/Python.framework\/Versions\/3.12\/lib\//{print $1}')
        for d in $deps; do
            install_name_tool -change "$d" "@loader_path/$(basename "$d")" "$f" 2>/dev/null || true
        done
        codesign -f -s - "$f" 2>/dev/null || true
    done
fi

# ---------- 2. PyInstaller und Abhängigkeiten für diesen Python ----------
if ! "$PY" -m pip --version >/dev/null 2>&1; then
    echo "Hole pip …"
    curl -sSL -o "$CACHE/get-pip.py" https://bootstrap.pypa.io/get-pip.py
    "$PY" "$CACHE/get-pip.py" --no-warn-script-location >/dev/null
fi
if ! PYTHONPATH="$PKGS" "$PY" -m PyInstaller --version >/dev/null 2>&1; then
    echo "Installiere PyInstaller, pyserial, certifi …"
    "$PY" -m pip -q install --target "$PKGS" pyinstaller pyserial certifi
fi

# ---------- 3. Liste der Standardmodule (für die Hülle) ----------
# Kein Handpflegen: alles, was dieser Python importieren kann, kommt mit —
# sonst bricht eine spätere Fassung an einem neuen Import.
ARGS="$CACHE/pyinstaller-args.txt"
"$PY" - "$ARGS" <<'PY'
import importlib, sys
verboten = {"antigravity", "this", "__hello__", "__phello__", "idlelib",
            "turtledemo", "test", "lib2to3", "ensurepip", "venv", "distutils",
            "pydoc_data", "tkinter.tix"}
args = []
for n in sorted(sys.stdlib_module_names):
    if n.startswith("_") or n in verboten:
        continue
    try:
        m = importlib.import_module(n)
    except Exception:
        continue
    args.append(("--collect-submodules " if hasattr(m, "__path__") else "--hidden-import ") + n)
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(args))
PY

# ---------- 4. Bündel bauen ----------
# TCL_LIBRARY/TK_LIBRARY: Ohne sie findet Tcl seine Daten nicht (der Pfad ist
# im Framework auf /Library/… einkompiliert) und PyInstaller meldet
# »tkinter installation is broken«.
BAU="$CACHE/bau"
rm -rf "$BAU" "$ZIEL/JamMan Card Tool.app"
TCL_LIBRARY="$FRAMEWORK/lib/tcl8.6" TK_LIBRARY="$FRAMEWORK/lib/tk8.6" \
PYTHONPATH="$PKGS" \
"$PY" -m PyInstaller --windowed --target-arch universal2 \
    --name "JamMan Card Tool" --icon "$HIER/jamman.icns" \
    --distpath "$ZIEL" --workpath "$BAU/work" --specpath "$BAU" \
    $(tr '\n' ' ' < "$ARGS") "$HIER/tools/mac_huelle_start.py" > "$CACHE/bau.log" 2>&1 \
    || { echo "BAU FEHLGESCHLAGEN — siehe $CACHE/bau.log"; tail -20 "$CACHE/bau.log"; exit 1; }
if grep -q "installation is broken" "$CACHE/bau.log"; then
    echo "ABBRUCH: PyInstaller hat tkinter verworfen (siehe $CACHE/bau.log)"; exit 1
fi

APP="$ZIEL/JamMan Card Tool.app"
[ -d "$APP" ] || { echo "ABBRUCH: $APP fehlt"; exit 1; }

# ---------- 5. Code ins Bündel (extern, damit Updates Dateien ersetzen) ----------
INNEN="$APP/Contents/Resources/programm"
mkdir -p "$INNEN/.jamman"
for datei in "$HIER"/.jamman/*.py; do cp "$datei" "$INNEN/.jamman/"; done
[ -d "$HIER/.jamman/docs" ] && cp -R "$HIER/.jamman/docs" "$INNEN/.jamman/docs"
cp "$HIER/LICENSE" "$HIER/README.de.md" "$HIER/README.md" "$INNEN/"
cp "$HIER/jamman.png" "$INNEN/" 2>/dev/null || true
cp -R "$HIER/Hilfe-Help-Aide-Ayuda-帮助" "$INNEN/"
find "$INNEN" \( -name "__pycache__" -o -name "*.log" -o -name "._*" \) -prune -exec rm -rf {} + 2>/dev/null || true

# ---------- 6. Fassung ins Bündel ----------
# plistlib statt PlistBuddy: PyInstaller legt CFBundleVersion nicht an, und
# PlistBuddy »Set« bricht dann ab (12.12.2026 beim ersten Lauf gesehen).
python3 - "$APP/Contents/Info.plist" "$FASSUNG" <<'PYPLIST'
import plistlib, sys
pfad, fassung = sys.argv[1], sys.argv[2]
with open(pfad, "rb") as f:
    daten = plistlib.load(f)
daten["CFBundleShortVersionString"] = fassung
daten["CFBundleVersion"] = fassung
with open(pfad, "wb") as f:
    plistlib.dump(daten, f)
PYPLIST

# ---------- 6b. Feste Signatur ----------
# Anlaß 12.12.2026 (Julius: »B«): Die ad-hoc-Signatur gibt jedem Bau eine eigene
# Kennung. macOS bindet die Ordnerfreigabe (Datenschutz & Sicherheit → Dateien &
# Ordner) an diese Kennung; nach jedem Update fragt es deshalb erneut. Mit einem
# festen Zertifikat bleibt die Kennung gleich und die Freigabe gilt weiter.
#
# Fehlt das Zertifikat (etwa auf dem CI-Rechner), wird wie bisher ad-hoc signiert —
# der Bau soll daran nicht scheitern, aber es steht deutlich im Protokoll. Ob eine
# Signatur die Nutzer erreicht, hängt daran, WER das DMG baut: das ausgelieferte
# Paket kommt aus der CI, und die hat kein Zertifikat.
# Die Arbeit macht tools/signiere_buendel.sh: es meldet, womit signiert wurde, und
# prüft die Signatur. Hier wird es vorerst aufgerufen — tools/baue_mac_dmg.sh ruft es
# nach seinen eigenen Änderungen am Bündel ein ZWEITES Mal auf; das letzte Wort hat
# die Signatur dort.
"$HIER/tools/signiere_buendel.sh" "$APP"

# ---------- 7. Nachsehen ----------
lipo -info "$APP/Contents/MacOS/JamMan Card Tool" | sed 's/^/  /'
"$APP/Contents/MacOS/JamMan Card Tool" --version 2>/dev/null | head -1 | sed 's/^/  /'
echo "Bündel: $APP ($(du -sh "$APP" | cut -f1))"
