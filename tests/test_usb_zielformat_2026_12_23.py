"""Regressionstest: Der USB-Weg darf nicht das globale UNTERORDNER-Format raten.

UNTERORDNER steht nach dem Start auf „xml“ (Mono, JamMan Solo). Seit
3.145.221 benutzte audio_aufs_pedal zielformat() ohne Argument. Wer eine
andere Karte geladen hatte oder gar keine, bekam so Mono für Stereo-Geräte
(oder umgekehrt). Das Zielformat hängt jetzt immer am tatsächlichen basis-Pfad.
"""
from __future__ import annotations

import ast
import importlib.util
import sys
from pathlib import Path

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_usbformat_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_usbformat_test"] = modul
    spec.loader.exec_module(modul)
    return modul


def test_zielformat_ohne_argument_ist_nur_der_alte_fallback():
    j = lade_werkzeug()
    # Nach dem Laden: Solo-Vorgabe, aber der tatsächliche Pfad entscheidet.
    assert j.UNTERORDNER == "xml"
    assert j.zielformat() == (44100, 16, 1)
    # Solo XT und Solo HD nutzen denselben Ordner; Delay ist ebenfalls stereo.
    for name in ("JamManSoloXT", "JamManSoloXT/", "JamManStereo", "JamManDelay"):
        assert j.zielformat(name) == (44100, 16, 2)
    assert j.zielformat("xml") == (44100, 16, 1)


def test_kein_zielformat_ohne_geraetepfad_im_ganzen_modul():
    """Stehende Regel: Geräteformate kommen aus dem Gerätepfad, nie global."""
    baum = ast.parse(QUELLE.read_text(encoding="utf-8"))
    aufrufe = [k for k in ast.walk(baum)
               if isinstance(k, ast.Call)
               and isinstance(k.func, ast.Name)
               and k.func.id == "zielformat"]
    assert aufrufe
    fehlend = [k.lineno for k in aufrufe if not k.args and not k.keywords]
    assert fehlend == [], (
        "zielformat() ohne basis hängt am globalen UNTERORDNER: %s" % fehlend)
