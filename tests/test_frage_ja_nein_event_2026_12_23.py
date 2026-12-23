"""Regressionstest: Die Return/Escape-Bindungen des Ja/Nein-Dialogs brauchen kein Event.

Anlaß 23.12.2026: Im CI-Fenstertest (englisch) schlug einmal „Eject drive“ fehl:
``frage_ja_nein.<locals>.<lambda>() missing 1 required positional argument: 'e'``.
Ein Tastenevent kann offenbar ohne Event-Objekt ankommen; die Bindung muß dann
trotzdem schließen.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_janein_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_janein_test"] = modul
    spec.loader.exec_module(modul)
    return modul


def test_bindungen_nehmen_fehlendes_event_an():
    tk = pytest.importorskip("tkinter")
    try:
        root = tk.Tk()
    except tk.TclError as fehler:
        pytest.skip("kein Tk-Bildschirm: %s" % fehler)
    root.withdraw()
    j = lade_werkzeug()
    antwort = {"wert": None}

    def ohne_event():
        for w in root.winfo_children():
            if isinstance(w, tk.Toplevel):
                skript = str(root.tk.call("bind", w._w, "<Return>"))
                treffer = re.search(r"\[([^\s\]]+) %#", skript)
                assert treffer, skript
                # Den registrierten Tcl-Befehl ohne Argumente aufrufen: das ist
                # genau der Fall „Handler ohne Event-Objekt“.
                root.tk.call(treffer.group(1))
                return
        root.after(20, ohne_event)

    def notaus():
        try:
            root.destroy()
        except Exception:
            pass

    root.after(50, ohne_event)
    root.after(3000, notaus)
    try:
        antwort["wert"] = j.frage_ja_nein(root, "Test", "Text")
    finally:
        try:
            root.destroy()
        except Exception:
            pass
    assert antwort["wert"] is True
