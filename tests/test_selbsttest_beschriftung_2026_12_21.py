"""Vormerkung 21.12.2026: Die absichtliche Ablehnung im Selbsttest klarer sagen.

Vorher stand dort „[ok] Befehl sichern meldet: Fehler: … ist kein Ordner …“ —
das liest sich wie ein Fehler, obwohl der Befehl richtig abgelehnt hat. Jetzt
heißt es „… lehnt fehlendes Ziel ab: …“, und die Kürzung läßt mehr erkennen.
"""
import importlib.util
import pathlib
import sys

QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"
TEXT = "[ok] Befehl %s lehnt fehlendes Ziel ab: %s"


def lade():
    name = "jamman_selbsttest_beschriftung"
    if name in sys.modules:
        return sys.modules[name]
    spez = importlib.util.spec_from_file_location(name, QUELLE)
    modul = importlib.util.module_from_spec(spez)
    sys.modules[name] = modul
    spez.loader.exec_module(modul)
    return modul


def test_neue_beschriftung_ist_in_acht_sprachen_uebersetzt():
    j = lade()
    j.sprache_setzen("de")
    deutsch = j.T(TEXT)
    assert "lehnt fehlendes Ziel ab" in deutsch
    for sprache in ("en", "fr", "es", "it", "pt", "ja", "zh"):
        j.sprache_setzen(sprache)
        uebersetzt = j.T(TEXT)
        assert uebersetzt != deutsch, "%s fehlt die Übersetzung" % sprache
        assert uebersetzt.count("%s") == 2


def test_die_kuerzung_laesst_die_entscheidende_aussage_stehen():
    text = QUELLE.read_text(encoding="utf-8")
    assert "str(fehler)[:120]" not in text
    assert 'T("[ok] Befehl %s lehnt fehlendes Ziel ab: %s") % (name, str(fehler))' in text
    assert "[ok] Befehl %s meldet: %s" not in text
