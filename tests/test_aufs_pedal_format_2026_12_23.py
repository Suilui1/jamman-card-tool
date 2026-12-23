"""Regression: schon passendes Audioformat wird nicht umgewandelt (23.12.2026).

Anlass: befehl_aufspielen verglich (rate, kanaele, bits) mit zielformat(basis),
das aber (rate, bits, kanaele) liefert. »passt« war deshalb immer falsch und
jede Datei lief unnötig durch wandle_nach_44k.
"""
from __future__ import annotations

import importlib.util
import math
import sys
import wave
from pathlib import Path

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_format_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_format_test"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


def ton_wav(pfad, kanaele=2):
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(kanaele)
        w.setsampwidth(2)
        w.setframerate(44100)
        rahmen = bytearray()
        for i in range(44100):
            wert = int(8000 * math.sin(2 * math.pi * 440 * i / 44100))
            rahmen += wert.to_bytes(2, "little", signed=True) * kanaele
        w.writeframes(rahmen)


def test_passende_wav_wird_nicht_umgewandelt(tmp_path, monkeypatch):
    j = lade_werkzeug()
    karte = tmp_path / "vol" / "JamManStereo"
    for nr in (1, 2):
        d = karte / ("Patch%02d" % nr)
        (d / "PhraseA").mkdir(parents=True)
        xml, kennung = j._neuer_patch_xml("JamManStereo", "Example %02d" % nr)
        (d / "patch.xml").write_bytes(xml)
        (d / "PhraseA" / "phrase.xml").write_bytes(
            j._neue_phrase_xml(kennung, "JamManStereo"))
        ton_wav(d / "PhraseA" / "phrase.wav")
    ton = tmp_path / "testton.wav"
    ton_wav(ton)
    monkeypatch.setattr(j, "EINSTELLUNG_DATEI", str(tmp_path / "einstellungen.cnf"))
    aufrufe = []
    monkeypatch.setattr(j, "wandle_nach_44k",
                        lambda *a, **k: (aufrufe.append(a), False)[1])
    pfad = j.befehl_aufspielen(str(karte), str(ton), None, True, am_ende=True)
    assert not aufrufe, "passende WAV wurde unnötig umgewandelt"
    assert Path(pfad).is_dir()
    assert len(j.patches(karte)) == 3
