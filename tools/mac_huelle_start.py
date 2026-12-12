"""Start der macOS-Hülle (PyInstaller-Bündel) für das JamMan Card Tool.

Das Bündel führt diesen Code selbst aus — deshalb steht in der Menüleiste
»JamMan Card Tool« und nicht »Python«. Der eigentliche Programmcode liegt
weiter AUSSERHALB des eingefrorenen Teils:
  Contents/Resources/programm/.jamman/jamman.py
So bleibt der Update-Weg wie bisher: Es werden Dateien ersetzt, nicht das
ganze Bündel.

Anlaß 12.12.2026: Julius wollte »Python« nicht in der Menüleiste sehen.
Gemessen: Shell-Bündel, umbenanntes Python-Binary und ein Starter im Bündel
zeigen alle »Python« — das Framework startet bei GUI-Programmen über
Python.app neu. Nur ein Bündel, das den Code selbst ausführt, trägt seinen
Namen. Einzelheiten: notizen/belege/pyinstaller-huelle-prototyp-2026-12-12.txt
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
import tkinter.colorchooser  # noqa: F401

bundel = os.path.dirname(os.path.dirname(sys.executable))
programm = os.path.join(bundel, "Resources", "programm")
jam = os.path.join(programm, ".jamman")

if not os.path.isfile(os.path.join(jam, "jamman.py")):
    # Klare Meldung statt Traceback, falls das Bündel unvollständig ist.
    import tkinter.messagebox as _mb
    _mb.showerror(
        "JamMan Card Tool",
        "Die Programmdateien fehlen im Bündel.\n\n"
        "Bitte das Programm noch einmal installieren.",
    )
    sys.exit(1)

os.chdir(jam)
sys.path.insert(0, jam)
# Manche alten Starter (und der Selbsttest nach Update in 3.145.186) geben den
# Skriptpfad als erstes Argument mit — der gehört nicht in argparse.
argumente = list(sys.argv[1:])
if argumente and os.path.abspath(argumente[0]) == os.path.abspath(
        os.path.join(jam, "jamman.py")):
    argumente = argumente[1:]
sys.argv = [os.path.join(jam, "jamman.py")] + (argumente or ["gui"])
runpy.run_path(os.path.join(jam, "jamman.py"), run_name="__main__")
