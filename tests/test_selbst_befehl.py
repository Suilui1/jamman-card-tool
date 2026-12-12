"""Der Selbstaufruf im Bündel darf den Skriptpfad nicht mitgeben.

Anlaß 12.12.2026 (Julius startete die App und bekam
»argument BEFEHL: invalid choice: …/jamman.py«): Nach einem Update startet
der Selbsttest das Programm mit `sys.executable`. In der Hülle ist das die
App selbst — der Skriptpfad landete als BEFEHL in argparse.
"""
import importlib.util
import pathlib
import sys

QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade():
    spec = importlib.util.spec_from_file_location("jamman_selbstbefehl", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def test_ohne_buendel_mit_skriptpfad(monkeypatch):
    modul = lade()
    monkeypatch.delattr(sys, "frozen", raising=False)
    befehl = modul._selbst_befehl("funktionstest")
    assert befehl[0] == sys.executable
    assert befehl[1].endswith("jamman.py")
    assert befehl[2] == "funktionstest"


def test_im_buendel_ohne_skriptpfad(monkeypatch):
    modul = lade()
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    befehl = modul._selbst_befehl("funktionstest")
    assert befehl == [sys.executable, "funktionstest"]
