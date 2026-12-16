"""Start der Windows-Hülle (PyInstaller) für das JamMan Card Tool.

Die Hülle bringt Python, Tk und pyserial mit und startet den eigentlichen
Programmcode aus ``.jamman`` neben der EXE. So läuft das Werkzeug auch auf
Windows-Rechnern ohne installiertes Python; der Code bleibt außerhalb der
Hülle und wird vom Selbstupdate weiter als Datei ersetzt.

Anlaß 16.12.2026: Das Windows-Setup verlangte bisher Python 3 mit tkinter und
zeigte in der Winget-Prüfung (saubere Umgebung ohne Python) einen Dialog, der
die stille Installation blockierte. Die macOS-Hülle (tools/mac_huelle_start.py)
macht dasselbe seit 12.12.2026.
"""
import os
import runpy
import sys

# Damit PyInstaller Tk und die benutzten Module mitnimmt. Die vollständige
# Standardbibliothek kommt zusätzlich über die Bau-Argumente mit.
import tkinter
import tkinter.ttk
import tkinter.filedialog
import tkinter.messagebox
import tkinter.font
import tkinter.colorchooser

# USB-Zugang und TLS: pyserial ist die einzige Fremdbibliothek des Werkzeugs.
try:
    import serial
    import serial.tools.list_ports  # noqa: F401
except Exception:          # ohne pyserial bleibt der Kartenleser-Weg nutzbar
    pass

try:
    import certifi  # noqa: F401
except Exception:
    pass

if getattr(sys, "frozen", False):
    ordner = os.path.dirname(sys.executable)
else:
    ordner = os.path.dirname(os.path.abspath(__file__))

jam = os.path.join(ordner, ".jamman")
ziel = os.path.join(jam, "jamman.py")

if not os.path.isfile(ziel):
    tkinter.messagebox.showerror(
        "JamMan Card Tool",
        "Die Programmdateien fehlen neben dem Programm.\n\n"
        "Bitte das Werkzeug noch einmal installieren.",
    )
    sys.exit(1)

# Wie der bisherige Starter: Arbeitsordner ist der Programmordner, der
# Programmcode liegt in .jamman.
os.chdir(ordner)
sys.path.insert(0, jam)
argumente = list(sys.argv[1:])
if argumente and os.path.abspath(argumente[0]) == os.path.abspath(ziel):
    argumente = argumente[1:]
sys.argv = [ziel] + (argumente or ["gui"])
runpy.run_path(ziel, run_name="__main__")
