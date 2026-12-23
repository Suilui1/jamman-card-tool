"""Regressionstest: „Ganz ans Ende“ findet bei Patch200 die erste Lücke.

Anlass 23.12.2026 (Kartenleser-Test auf Ubuntu): Auf der Karte lagen
Patch01–Patch25 und Patch200. Die Voreinstellung „Ganz ans Ende“ rechnete
max(belegt)+1 = 201 und brach mit „Platz 200 ist belegt“ ab, obwohl Patch26
frei war. Jetzt gilt die erste Lücke — und der Rückfall wird gesagt.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import math
import struct
import sys
import wave
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_ende_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_ende_test"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


def karte_mit_patch200(ziel):
    """Patch01–25 und Patch200 — wie im Kartenleser-Test vom 23.12.2026."""
    for nr in range(1, 26):
        (ziel / ("Patch%02d" % nr)).mkdir(parents=True, exist_ok=True)
    (ziel / "Patch200").mkdir(parents=True, exist_ok=True)
    return ziel


def wav_schreiben(pfad):
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(44100)
        rahmen = bytearray()
        for i in range(44100):
            wert = int(8000 * math.sin(2 * math.pi * 440 * i / 44100))
            rahmen += struct.pack("<hh", wert, wert)
        w.writeframes(rahmen)


def test_am_ende_faellt_auf_die_erste_luecke_zurueck(tmp_path):
    j = lade_werkzeug()
    karte = karte_mit_patch200(tmp_path / "JamManSoloXT")
    hinweise = []
    assert j.naechste_nummer(str(karte), am_ende=True,
                             hinweis=hinweise.append) == "26"
    assert hinweise == [
        "Nach Patch200 ist kein Platz mehr — nehme den ersten freien Platz: "
        "Patch26."]


def test_ohne_grenzproblem_bleibt_am_ende_am_ende(tmp_path):
    j = lade_werkzeug()
    karte = tmp_path / "JamManSoloXT"
    for nr in (1, 2, 3, 5):
        (karte / ("Patch%02d" % nr)).mkdir(parents=True)
    hinweise = []
    assert j.naechste_nummer(str(karte), am_ende=True,
                             hinweis=hinweise.append) == "06"
    assert hinweise == []


def test_volle_karte_meldet_weiter_den_fehler(tmp_path):
    j = lade_werkzeug()
    karte = tmp_path / "JamManSoloXT"
    for nr in range(1, 201):
        (karte / ("Patch%02d" % nr)).mkdir(parents=True)
    with pytest.raises(SystemExit) as fehler:
        j.naechste_nummer(str(karte), am_ende=True)
    assert "Platz 200 ist belegt" in str(fehler.value)


def test_befehl_aufspielen_sagt_den_rueckfall(tmp_path):
    j = lade_werkzeug()
    karte = karte_mit_patch200(tmp_path / "JamManSoloXT")
    d = karte / "Patch01"
    (d / "PhraseA").mkdir(exist_ok=True)
    xml, kennung = j._neuer_patch_xml("JamManSoloXT", "Example 01")
    (d / "patch.xml").write_bytes(xml)
    (d / "PhraseA" / "phrase.xml").write_bytes(
        j._neue_phrase_xml(kennung, "JamManSoloXT"))
    wav_schreiben(d / "PhraseA" / "phrase.wav")
    ton = tmp_path / "neu.wav"
    wav_schreiben(ton)
    meldungen = []
    with contextlib.redirect_stdout(io.StringIO()):
        pfad = j.befehl_aufspielen(str(karte), str(ton), None, True,
                                   am_ende=True,
                                   melden=lambda text: meldungen.append(text))
    assert Path(pfad) == karte / "Patch26"
    assert any("Nach Patch200 ist kein Platz mehr" in str(m)
               for m in meldungen)
