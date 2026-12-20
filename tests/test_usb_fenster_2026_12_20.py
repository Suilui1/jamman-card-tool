"""Smoke-Test für das USB-Fenster (20.12.2026).

Anlaß: `_usb_fenster_bauen` war die zweitgrößte Lücke der Coverage-Messung
(1587 von 1943 Anweisungen nie ausgeführt). Das Fenster lässt sich ohne
Gerät bauen: der Aufbau ruft das USB-Modul nicht. Geprüft wird, daß es
entsteht, die erwarteten Aktionen anbietet und ein zweiter Aufruf dasselbe
Fenster holt statt ein zweites zu öffnen.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_usbfenster_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_usbfenster_test"] = modul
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


def test_usb_fenster_baut_ohne_geraet_und_bleibt_ein_fenster():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    vorher = dict(j._USB_FENSTER)
    f = None
    try:
        j.usb_fenster(root)
        f = j._USB_FENSTER.get("fenster")
        assert f is not None
        assert f.title() == j.T("Pedal über USB")
        assert callable(getattr(f, "jamman_audio_starten", None))
        assert callable(getattr(f, "jamman_holen_starten", None))
        assert len(f.winfo_children()) >= 5

        anzahl = len([w for w in root.winfo_children()
                      if w.winfo_class() == "Toplevel"])
        j.usb_fenster(root)
        anzahl_danach = len([w for w in root.winfo_children()
                             if w.winfo_class() == "Toplevel"])
        assert anzahl_danach == anzahl
        assert j._USB_FENSTER.get("fenster") is f
    finally:
        try:
            if f is not None and f.winfo_exists():
                f.destroy()
        except Exception:
            # Fenster kann nach einem Fehlschlag schon zerstört sein.
            pass
        j._USB_FENSTER.clear()
        j._USB_FENSTER.update(vorher)
        root.destroy()
