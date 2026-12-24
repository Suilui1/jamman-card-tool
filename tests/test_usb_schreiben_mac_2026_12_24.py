"""Regression 24.12.2026 — macOS: USB-Schreiben blieb in tcdrain hängen.

Am Intel-Mac (macOS 15.8.5) blieb der USB-Schreibtest nach der ersten Anfrage
in `tcdrain` stehen; das Pedal antwortete danach nicht mehr (nur mit Aus- und
Einschalten wiederzubeleben). Der 176444-Byte-Testton ging durch, sobald
tcdrain auf macOS übersprungen und in 1024-Byte-Stücken geschrieben wurde.
"""
from __future__ import annotations

import importlib.util
import os
import sys
import termios
from pathlib import Path

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "greenglass.py"


def lade_greenglass():
    spec = importlib.util.spec_from_file_location("greenglass_mac_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["greenglass_mac_test"] = modul
    spec.loader.exec_module(modul)
    return modul


class _Leser:
    def __init__(self, *werte):
        self.werte = list(werte)

    def i64(self):
        return self.werte.pop(0) if self.werte else 0


class _Port:
    def __init__(self):
        self.aufrufe = []

    def anfrage(self, mid, nutz=b"", frist=None, wartezeit=None):
        self.aufrufe.append((mid, nutz))
        if mid == 10:                      # MSG_FILE_OPEN
            return 2, _Leser(7, 0)
        return 2, None                     # MSG_SUCCESS = 2


def test_schreibe_datei_nimmt_auf_mac_1024_byte_stuecke(monkeypatch):
    gg = lade_greenglass()
    monkeypatch.setattr(gg.sys, "platform", "darwin")
    g = object.__new__(gg.JamManUSB)
    g.port = _Port()
    daten = b"x" * 5000
    g.schreibe_datei("/x/test.bin", daten)
    groessen = [len(nutz) - 12 for mid, nutz in g.port.aufrufe if mid == 14]
    assert groessen and max(groessen) == 1024, groessen[:5]
    assert sum(groessen) == len(daten)


def test_schreiben_ruft_auf_mac_kein_tcdrain(monkeypatch):
    gg = lade_greenglass()
    monkeypatch.setattr(gg.sys, "platform", "darwin")
    lesen, schreiben = os.pipe()
    try:
        p = object.__new__(gg._Port)
        p.fd = schreiben
        p._termios = termios
        monkeypatch.setattr(termios, "tcdrain",
                            lambda fd: (_ for _ in ()).throw(
                                AssertionError("tcdrain darf auf macOS nicht warten")))
        p._schreiben(b"abc")
    finally:
        os.close(lesen)
        os.close(schreiben)
