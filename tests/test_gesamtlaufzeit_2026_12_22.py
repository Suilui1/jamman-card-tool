"""Regressionstests zur Gesamtlaufzeit-Zeile (3.145.246, 22.12.2026).

Julius: »Anzeige der Gesamtlaufzeit aller geladen Patches DAU gerecht«. Die
Zeile steht im Hauptfenster unter dem Pfad; gerechnet wird im zentralen
neu_laden(). Diese Tests halten Format und Übersetzungen fest.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
QUELLE = WURZEL / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman"] = modul
    spec.loader.exec_module(modul)
    return modul


j = lade_werkzeug()
j.sprache_setzen("de")

HINWEIS = ("Kopie auf dem Rechner — Änderungen hier wirken nicht auf das Pedal. "
           "Am Pedal geändert? »Pedal über USB« → »Ganze Kopie ins "
           "Hauptfenster holen …«")
SPRACHEN = ("en", "fr", "es", "it", "pt", "ja", "zh")


def zeile(nr, dauer):
    return {"nummer": nr, "dauer": dauer, "hat_ton": True}


def test_leere_liste_ergibt_keine_zeile():
    assert j.gesamtzeit_text([]) == ""
    assert j.gesamtzeit_text(None) == ""
    # Hinweiszeilen ohne Nummer zählen nicht mit.
    assert j.gesamtzeit_text([{"text": "  Hinweis"}]) == ""


def test_ein_patch_und_mehrere_patches():
    j.sprache_setzen("de")
    assert j.gesamtzeit_text([zeile(1, 34.0)]) == "1 Patch · zusammen 0:34 Minuten"
    # 34,0 + 59,9 = 93,9 s → gerundet 94 s = 1:34 Minuten.
    assert j.gesamtzeit_text([zeile(1, 34.0), zeile(2, 59.9)]) == (
        "2 Patches · zusammen 1:34 Minuten")


def test_stundenformat_ab_einer_stunde():
    j.sprache_setzen("de")
    assert j.gesamtzeit_text([zeile(1, 3600.0)]) == (
        "1 Patch · zusammen 1:00:00 Stunden")
    assert j.gesamtzeit_text([zeile(1, 3661.4), zeile(2, 10.0)]) == (
        "2 Patches · zusammen 1:01:11 Stunden")


def test_alle_acht_sprachen_haben_eigene_texte():
    for sprache in ("de",) + SPRACHEN:
        j.sprache_setzen(sprache)
        text = j.gesamtzeit_text([zeile(1, 34.0), zeile(2, 59.9)])
        assert "1:34" in text, (sprache, text)
        hinweis = j.T(HINWEIS)
        assert "USB" in hinweis, (sprache, hinweis)
        assert "Ganze Kopie" not in hinweis.split("→")[0] if sprache == "de" else True
    for sprache in SPRACHEN:
        j.sprache_setzen(sprache)
        assert j.T(HINWEIS) != HINWEIS, sprache
