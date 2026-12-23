"""Regressionstest für den atomaren Schreibweg von befehl_aufspielen.

Beim Umbau auf temp + os.replace (14.12.2026) blieb im Zweig „nur Stille“
ein shutil.rmtree(zielpfad) stehen. Damit wurde der ALTE Patch gelöscht,
der neue lag aber nur in temp. Gefunden beim Durchsehen der Änderungen nach
3.145.198 (Thomas' letztem bestätigten Erfolg mit dem JamMan Stereo).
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
    spec = importlib.util.spec_from_file_location("jamman_aufspielen_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_aufspielen_test"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


def wav_schreiben(pfad, ton=True):
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(44100)
        if ton:
            rahmen = bytearray()
            for i in range(44100):
                wert = int(8000 * math.sin(2 * math.pi * 440 * i / 44100))
                rahmen += struct.pack("<hh", wert, wert)
        else:
            rahmen = b"\0" * (44100 * 2 * 2)
        w.writeframes(rahmen)


def stereo_karte(j, ziel):
    """Ein vollständiger Stereo-Patch als Vorlage (wie vom Gerät)."""
    d = ziel / "Patch01"
    (d / "PhraseA").mkdir(parents=True)
    xml, kennung = j._neuer_patch_xml("JamManStereo", "Example 01")
    (d / "patch.xml").write_bytes(xml)
    (d / "PhraseA" / "phrase.xml").write_bytes(
        j._neue_phrase_xml(kennung, "JamManStereo"))
    wav_schreiben(d / "PhraseA" / "phrase.wav")
    return ziel


def test_stille_datei_laesst_den_alten_patch_unversehrt(tmp_path, monkeypatch):
    j = lade_werkzeug()
    karte = stereo_karte(j, tmp_path / "JamManStereo")
    alt = (karte / "Patch01" / "PhraseA" / "phrase.wav").read_bytes()
    still = tmp_path / "still.wav"
    wav_schreiben(still, ton=False)
    monkeypatch.setattr(j, "_sicherungswurzel_aktuell",
                        lambda: str(tmp_path / "sicherung"))

    with pytest.raises(SystemExit):
        with contextlib.redirect_stdout(io.StringIO()):
            # Platz 1 ist zugleich die Vorlage: der Fall aus dem Umbau.
            j.befehl_aufspielen(str(karte), str(still), None, True, platz="1")

    assert (karte / "Patch01" / "PhraseA" / "phrase.wav").exists()
    assert (karte / "Patch01" / "PhraseA" / "phrase.wav").read_bytes() == alt
    assert not (karte / "Patch01.neu").exists()


def test_ton_ueberschreibt_die_eigene_vorlage_am_selben_platz(tmp_path, monkeypatch):
    j = lade_werkzeug()
    karte = stereo_karte(j, tmp_path / "JamManStereo")
    ton = tmp_path / "DaDaDa-1Takt.wav"
    wav_schreiben(ton)
    monkeypatch.setattr(j, "_sicherungswurzel_aktuell",
                        lambda: str(tmp_path / "sicherung"))

    with contextlib.redirect_stdout(io.StringIO()):
        pfad = j.befehl_aufspielen(str(karte), str(ton), None, True, platz="1")

    assert Path(pfad) == karte / "Patch01"
    assert j.wav_info(str(karte / "Patch01" / "PhraseA" / "phrase.wav"))[0] == 1.0
    assert not (karte / "Patch01.neu").exists()
    assert not (karte / "Patch01.alt").exists()
