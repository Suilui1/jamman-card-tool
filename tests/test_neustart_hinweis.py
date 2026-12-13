"""Tests für den Neustart-Hinweis nach einer Aktualisierung (13.12.2026).

Anlaß: Julius beim Update 196 → 198: »es gibt nur ein delay bis zum start der neuen
version, keine optische rückmeldung, könnte DAU erschrecken«. Der Hinweis bleibt
vorn, bis die neue Instanz ihre Marke geschrieben hat.

Aufruf:  python -m pytest tests/test_neustart_hinweis.py -q
"""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

import pytest

# Der Debian-Bau führt die Einzeltests OHNE Tk aus (13.12.2026: »ModuleNotFoundError:
# No module named 'tkinter'«, der ganze Bau wurde rot). Ohne Tk gibt es nichts zu prüfen.
tkinter = pytest.importorskip("tkinter")

WURZEL = Path(__file__).resolve().parents[1]
QUELLE = WURZEL / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman"] = modul
    spec.loader.exec_module(modul)
    return modul


j = lade_werkzeug()
j.sprache_setzen("de")


def noch_da(fenster) -> bool:
    """Lebt das Fenster noch? (Ein zerstörtes Tk meldet das nur bei winfo_exists,
    update() läuft still weiter — am 13.12.2026 genau so gemessen.)"""
    try:
        return bool(fenster.winfo_exists())
    except tkinter.TclError:
        return False


def pumpe(fenster, sekunden=2.0):
    """Die Ereignisschleife laufen lassen, ohne mainloop zu blockieren."""
    ende = time.time() + sekunden
    while time.time() < ende:
        try:
            fenster.update()
        except tkinter.TclError:
            return False
        if not noch_da(fenster):
            return False
        time.sleep(0.02)
    return noch_da(fenster)


def test_hinweis_schliesst_wenn_die_neue_fassung_da_ist(tmp_path):
    app = tmp_path / "JamMan Card Tool.app"
    (app / "Contents" / "Resources" / "programm").mkdir(parents=True)
    (app / "Contents" / "Resources" / "programm" / "neustart-erreicht.txt").write_text("da")
    fenster = tkinter.Tk()
    fenster.withdraw()
    j._neustart_hinweis(fenster, str(app), frist=5.0)
    # MINDESTZEIT (13.12.2026): Die neue Fassung schreibt ihre Marke oft, bevor der
    # Hinweis gezeichnet ist. Er bleibt deshalb mindestens 1,6 s stehen.
    pumpe(fenster, 0.8)
    assert noch_da(fenster), "Der Hinweis war zu schnell weg — die Mindestzeit fehlt."
    pumpe(fenster, 1.6)
    assert not noch_da(fenster), "Der Hinweis hätte nach der Mindestzeit schließen müssen."


def test_hinweis_bleibt_wenn_die_neue_fassung_sich_nicht_meldet(tmp_path):
    app = tmp_path / "JamMan Card Tool.app"
    (app / "Contents" / "Resources" / "programm").mkdir(parents=True)
    fenster = tkinter.Tk()
    fenster.withdraw()
    j._neustart_hinweis(fenster, str(app), frist=0.4)
    pumpe(fenster, 1.2)
    # Nach der Frist steht der Hinweis weiter und sagt, was zu tun ist.
    assert noch_da(fenster), "Der Hinweis darf nicht verschwinden, wenn nichts kommt."
    fenster.destroy()
