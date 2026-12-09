"""Doppelklick auf einen Patch: starten oder anhalten.

Anlaß (9.12.2026, Julius): »wenn ich mit maus auf z.b. patch13 doppelklicke startet
es den track aber in weiterer doppel klick stopt ihn nicht«.
"""
import importlib.util
import pathlib
import sys

QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade():
    name = "jamman_doppelklick"
    if name in sys.modules:
        return sys.modules[name]
    spez = importlib.util.spec_from_file_location(name, QUELLE)
    modul = importlib.util.module_from_spec(spez)
    sys.modules[name] = modul
    spez.loader.exec_module(modul)
    return modul


def test_laufender_patch_geht_zum_anfang():
    j = lade()
    assert j.doppelklick_entscheidung(13, 13, True) == "anfang"


def test_anderer_patch_startet():
    j = lade()
    assert j.doppelklick_entscheidung(13, 7, True) == "start"


def test_nichts_laeuft_startet():
    j = lade()
    assert j.doppelklick_entscheidung(13, 13, False) == "start"
    assert j.doppelklick_entscheidung(13, None, False) == "start"


def test_ohne_auswahl_startet_nicht_mit_stopp():
    j = lade()
    assert j.doppelklick_entscheidung(None, None, True) == "start"
