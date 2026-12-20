"""Smoke-Test für den Diagnose-Befehl `selbsttest` (20.12.2026).

`selbsttest` war nach der Coverage-Messung nie ausgeführt worden (327 von
328 Anweisungen). Er sammelt System-, Tk- und Dateiangaben für einen
Fehlerbericht und startet interne Tonprüfungen. Der Test ruft ihn auf und
prüft nur: kein Absturz, ein Bericht mit Ergebnis, keine Befundzeile.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_selbsttest_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_selbsttest_test"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


def test_selbsttest_laeuft_und_meldet_keine_befunde():
    pytest.importorskip("tkinter")
    j = lade_werkzeug()
    ausgabe = io.StringIO()
    with contextlib.redirect_stdout(ausgabe):
        ergebnis = j.selbsttest(None)
    text = ausgabe.getvalue()
    assert ergebnis == 0
    assert "System:" in text
    assert "Ergebnis:" in text
    assert "[FEHL" not in text
