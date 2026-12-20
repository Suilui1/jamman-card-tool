"""Smoke-Tests für bisher nie aufgerufene Dialoge (20.12.2026).

Anlaß: Die Coverage-Messung zeigte, daß `_frage_text`, `_anleitung_fenster`,
`bericht_fenster`, `frage_tempo_aus_laenge`, `frage_aufs_pedal` und
`beschreibung_fenster` in den bisherigen Testläufen nie ausgeführt wurden.
Die Tests öffnen sie mit einem echten Tk, sehen hinein und schließen sie
wieder (ohne Bildschirm übersprungen).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_dialoge_neu", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_dialoge_neu"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


def tk_wurzel():
    tk = pytest.importorskip("tkinter")
    root = None
    try:
        root = tk.Tk()
    except tk.TclError as fehler:
        pytest.skip("kein Tk-Bildschirm: %s" % fehler)
    if root is None:              # pytest.skip wirft; das weiß CodeQL nicht
        pytest.skip("kein Tk-Bildschirm")
    root.withdraw()
    return tk, root


def alle_kinder(w):
    for kind in w.winfo_children():
        yield kind
        yield from alle_kinder(kind)


def toplevel(root):
    return [w for w in root.winfo_children() if w.winfo_class() == "Toplevel"][-1]


def knoepfe(dialog):
    return [w.knopf_objekt for w in alle_kinder(dialog)
            if getattr(w, "ist_knopf", False)]


def test_frage_text_gibt_die_eingabe_zurueck():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    gesehen = {}

    def bedienen():
        d = toplevel(root)
        gesehen["titel"] = d.title()
        feld = [w for w in alle_kinder(d) if w.winfo_class() == "Entry"][0]
        gesehen["vorgabe"] = feld.get()
        feld.delete(0, "end")
        feld.insert(0, "  abc  ")
        [k for k in knoepfe(d) if k.cget("text") == "OK"][0].invoke()

    try:
        root.after(200, bedienen)
        wert = j._frage_text(root, "Titel", "Frage", "vor")
    finally:
        root.destroy()
    assert wert == "abc"
    assert gesehen == {"titel": "Titel", "vorgabe": "vor"}


def test_frage_text_abbrechen_gibt_none():
    j = lade_werkzeug()
    tk, root = tk_wurzel()

    def bedienen():
        d = toplevel(root)
        [k for k in knoepfe(d) if k.cget("text") == "Abbrechen"][0].invoke()

    try:
        root.after(200, bedienen)
        wert = j._frage_text(root, "Titel", "Frage", "vor")
    finally:
        root.destroy()
    assert wert is None


def test_anleitung_fenster_zeigt_den_text():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    try:
        f = j._anleitung_fenster(root, "Zeile eins\nZeile zwei", "Meine Anleitung")
        assert f.title() == "Meine Anleitung"
        texte = [w.get("1.0", "end") for w in alle_kinder(f)
                 if w.winfo_class() == "Text"]
        assert texte and "Zeile zwei" in texte[0]
        f.destroy()
    finally:
        root.destroy()


def test_bericht_fenster_zeigt_den_bericht():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    try:
        j.bericht_fenster(root, "Berichtsinhalt 123")
        d = toplevel(root)
        assert d.title() == j.T("Selbsttest")
        texte = [w.get("1.0", "end") for w in alle_kinder(d)
                 if w.winfo_class() == "Text"]
        assert texte and "Berichtsinhalt 123" in texte[0]
        d.destroy()
    finally:
        root.destroy()


def test_frage_tempo_aus_laenge_zeigt_vorschlaege():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    gesehen = {}

    def schliessen():
        d = toplevel(root)
        gesehen["titel"] = d.title()
        listen = [w for w in alle_kinder(d) if w.winfo_class() == "Listbox"]
        gesehen["anzahl"] = listen[0].size() if listen else 0
        d.destroy()

    try:
        root.after(200, schliessen)
        wert = j.frage_tempo_aus_laenge(root, 121.0)
    finally:
        root.destroy()
    assert wert is None
    assert gesehen.get("titel") == "Tempo aus der Länge"
    assert gesehen.get("anzahl", 0) > 0


def test_frage_aufs_pedal_oeffnet_sich():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    gesehen = {}

    def schliessen():
        d = toplevel(root)
        gesehen["titel"] = d.title()
        d.destroy()

    try:
        root.after(200, schliessen)
        wert = j.frage_aufs_pedal(root, "beispiel.wav", 121.0)
    finally:
        root.destroy()
    assert wert is None
    assert gesehen.get("titel") == "Aufspielen"


def test_beschreibung_fenster_oeffnet_sich(tmp_path):
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    gesehen = {}

    def schliessen():
        d = toplevel(root)
        gesehen["titel"] = d.title()
        d.destroy()

    try:
        root.after(200, schliessen)
        wert = j.beschreibung_fenster(root, str(tmp_path))
    finally:
        root.destroy()
    assert wert is None
    assert gesehen.get("titel") == "Beschreibung"
