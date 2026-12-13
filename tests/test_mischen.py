"""Ton und Klick mischen (A, 13.12.2026).

Anlaß: Ton und Klick liefen als zwei Abspielprozesse und starteten gemessen
7–20 ms versetzt. Seit 3.145.208 werden sie vor dem Start in EINE WAV gemischt
(amix, normalize=0, alimiter level=false). Diese Tests prüfen Dauer, Kanäle,
Klemmungen und die Lage des Klicks — sie brauchen ffmpeg und überspringen sich
sonst (die CI hat ffmpeg nicht überall).

Aufruf:  python -m pytest tests/test_mischen.py -q
"""
from __future__ import annotations

import array
import importlib.util
import math
import os
import pathlib
import struct
import sys
import wave

import pytest


QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade():
    spec = importlib.util.spec_from_file_location("jamman_mischen", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_mischen"] = modul
    spec.loader.exec_module(modul)
    return modul


def _lies(pfad):
    with wave.open(str(pfad)) as w:
        ch, rate, n = w.getnchannels(), w.getframerate(), w.getnframes()
        return ch, rate, n, struct.unpack("<%dh" % (n * ch), w.readframes(n))


def _ton(pfad, dauer=2.0, rate=44100):
    a = array.array("h")
    for i in range(int(rate * dauer)):
        v = int(9000 * math.sin(2 * math.pi * 440 * i / rate))
        a.append(v)
        a.append(v)
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(a.tobytes())


def _rms(seq):
    return math.sqrt(sum(x * x for x in seq) / max(1, len(seq)))


def test_mischen_haelt_dauer_pegel_und_klicklage(tmp_path):
    j = lade()
    if not j.werkzeug_pfad("ffmpeg"):
        pytest.skip("ffmpeg fehlt")
    ton = tmp_path / "ton.wav"
    _ton(ton)
    klick = j.klick_spur(2.0, 120, 4, 0.0, 80, "betonung")
    assert klick
    try:
        mix = j.mische_ton_und_klick(str(ton), klick)
        assert mix and pathlib.Path(mix).is_file()
        ch, rate, n, daten = _lies(mix)
        ch0, rate0, n0, ton_daten = _lies(ton)
        assert (ch, rate) == (2, 44100) == (ch0, rate0)
        assert abs(n - n0) <= 2                       # gleiche Länge
        assert sum(1 for x in daten if abs(x) >= 32767) == 0   # keine Klemmung
        # Der Limiter verschiebt BEIDE gleich; nach dieser Korrektur ist der
        # Unterschied zwischen den Schlägen null und auf den Schlägen groß.
        t, m = ton_daten[0::2], daten[0::2]
        i, k = int(0.2 * rate), int(0.4 * rate)
        lag = max(range(0, 400),
                  key=lambda L: sum(t[x] * m[x + L] for x in range(i, k, 20)))
        zwischen = [m[x + lag] - t[x] for x in range(i, k)]
        schlag = [m[x + lag] - t[x] for x in range(int(0.5 * rate), int(0.55 * rate))]
        assert _rms(zwischen) < 50
        assert _rms(schlag) > _rms(zwischen) + 1000
    finally:
        for p in (klick, mix if "mix" in locals() else None):
            try:
                if p:
                    os.unlink(p)
            except OSError:
                pass


def test_mischen_ab_position(tmp_path):
    j = lade()
    if not j.werkzeug_pfad("ffmpeg"):
        pytest.skip("ffmpeg fehlt")
    ton = tmp_path / "ton.wav"
    _ton(ton, 2.0)
    klick = j.klick_spur(2.0, 120, 4, 0.0, 80, "hoch")
    try:
        mix = j.mische_ton_und_klick_ab(str(ton), 0.5, klick)
        assert mix
        _ch, rate, n, _daten = _lies(mix)
        assert abs(n / rate - 1.5) < 0.01
    finally:
        for p in (klick, mix if "mix" in locals() else None):
            try:
                if p:
                    os.unlink(p)
            except OSError:
                pass


def test_ohne_ffmpeg_kein_mischen(monkeypatch, tmp_path):
    j = lade()
    ton = tmp_path / "t.wav"
    _ton(ton, 0.2)
    monkeypatch.setattr(j, "werkzeug_pfad", lambda name: None)
    assert j.mische_ton_und_klick(str(ton), str(ton)) is None
