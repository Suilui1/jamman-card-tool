"""Tests für den Fortschrittsdialog (20.12.2026).

Anlaß: Nach der Coverage-Messung waren 132 von 144 Anweisungen der Klasse
`Fortschritt` nie ausgeführt. Die Tests bauen das Fenster mit einem echten
Tk (ohne Bildschirm übersprungen) und prüfen Balken, Text, Kriechen,
Stop und Schließen.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_fortschritt_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_fortschritt_test"] = modul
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


def test_setzen_zeigt_balken_und_text():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    p = j.Fortschritt(root, "Sicherung läuft")
    try:
        p.setzen(0.42, "Hallo Welt")
        assert p.fenster is not None
        assert p.text.get() == "Hallo Welt"
        assert p.anteil == pytest.approx(0.42)
        koordinaten = p.leinwand.coords(p.balken)
        assert koordinaten[2] == pytest.approx(0.42 * j.Fortschritt.BREITE)
        assert p.fenster.title() == "Sicherung läuft"
        assert p in j._BALKEN
    finally:
        try:
            p.schliessen()
        except Exception:
            # Beim Aufräumen nach einem Fehler kann das Fenster schon zu sein.
            pass
        root.destroy()


def test_kriechen_geht_nur_bis_kurz_vors_ziel():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    p = j.Fortschritt(root, "Kriechtest")
    try:
        p.setzen(0.20, "läuft")
        p.kriechen(0.50)
        assert p.anteil == pytest.approx(0.21)
        p.kriechen(0.18)           # Ziel schon überschritten: keine Bewegung
        assert p.anteil == pytest.approx(0.21)
        for _ in range(100):
            p.kriechen(1.0)
        assert p.anteil <= 0.95
    finally:
        try:
            p.schliessen()
        except Exception:
            # Beim Aufräumen nach einem Fehler kann das Fenster schon zu sein.
            pass
        root.destroy()


def test_stop_ruft_abbbruch_und_zeigt_meldung():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    gestoppt, meldungen = [], []
    p = j.Fortschritt(
        root, "Import läuft",
        stopp=lambda: gestoppt.append(1),
        nach_stopp=lambda: "Grund: Platz voll\nzweite Zeile",
        melden=lambda text: meldungen.append(text))
    try:
        p.setzen(0.10, "läuft")
        p._stoppen()
        assert gestoppt == [1]
        assert p.zu is True
        assert "Grund: Platz voll" in p.text.get()
        assert meldungen and "Der Import wurde abgebrochen." in meldungen[0]
        assert "zweite Zeile" in meldungen[0]
    finally:
        try:
            p.schliessen()
        except Exception:
            # Beim Aufräumen nach einem Fehler kann das Fenster schon zu sein.
            pass
        root.destroy()


def test_schliessen_zaehlt_offene_fenster_zurueck():
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    p = j.Fortschritt(root, "Zählertest")
    try:
        p.setzen(0.1, "x")
        assert p.fenster is not None
        offen_vorher = j.Fortschritt.offen
        p.schliessen()
        assert p.zu is True
        assert j.Fortschritt.offen == offen_vorher - 1
        assert p not in j._BALKEN
    finally:
        root.destroy()
