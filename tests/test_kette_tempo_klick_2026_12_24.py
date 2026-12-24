"""Regression 24.12.2026 — Tempo, Taktart und Klick laufen in der Kette mit.

Julius: „nächster patch nimmt die tempo informationen nicht mit, auch der
klick kommt nicht mit“ und „in der wellenform kann ich mit den pfeiltasten vor
und zurück scrollen aber nicht mit der maus“.
"""
from __future__ import annotations

import sys
import time
import wave
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from test_gui_restliche_2026_12_20 import (
    alle, fahre, grund, karte_und_patch, lade_werkzeug)


def karte_bauen(j, ziel, anzahl=3, dauer=4.0):
    ziel.mkdir(parents=True, exist_ok=True)
    for nr in range(1, anzahl + 1):
        d = ziel / ("Patch%02d" % nr)
        (d / "PhraseA").mkdir(parents=True, exist_ok=True)
        xml, kennung = j._neuer_patch_xml("JamManSoloXT", "Example %02d Test" % nr)
        (d / "patch.xml").write_bytes(xml)
        (d / "PhraseA" / "phrase.xml").write_bytes(
            j._neue_phrase_xml(kennung, "JamManSoloXT"))
        with wave.open(str(d / "PhraseA" / "phrase.wav"), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(44100)
            w.writeframes(b"\0" * int(44100 * dauer) * 4)
    return ziel


def tempo_setzen(j, patch, bpm, schlaege=4, nenner=4):
    ph = Path(patch) / "PhraseA" / "phrase.xml"
    text = ph.read_text(encoding="utf-8")
    ph.write_text(j.phrase_mit_tempo(text, bpm, schlaege, nenner),
                  encoding="utf-8")


class _Spieler:
    """Kein echter Ton: der Ersatzspieler läuft, bis er beendet wird."""

    def __init__(self):
        self.beendet = False

    def poll(self):
        return 0 if self.beendet else None

    def terminate(self):
        self.beendet = True

    def wait(self, timeout=None):
        return 0

    def kill(self):
        self.beendet = True


def warten(root, bedingung, sekunden=15):
    t0 = time.time()
    while time.time() - t0 < sekunden:
        root.update()
        if bedingung():
            return True
        time.sleep(0.01)
    return False


def haken_an(root, text):
    """Den sichtbaren Haken mit diesem Text anmachen (falls er schon an ist: lassen)."""
    for w in alle(root):
        try:
            if (w.winfo_class() in ("Checkbutton", "TCheckbutton")
                    and str(w.cget("text")).strip() == text and w.winfo_ismapped()):
                if not bool(w.getvar(str(w.cget("variable")))):
                    w.invoke()
                return w
        except Exception:
            continue
    raise AssertionError("Haken nicht gefunden: %r" % text)


def test_kette_nimmt_tempo_taktart_und_klick_mit(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = karte_bauen(j, tmp_path / "karte" / "JamManSoloXT")
    tempo_setzen(j, karte / "Patch01", 120.0, 4, 4)
    tempo_setzen(j, karte / "Patch02", 90.0, 3, 4)
    # Die Vorlage enthält 90 BPM — für „kein gespeichertes Tempo“ auf 0 setzen.
    # Dann gilt der gemessene Wert der Felder (120).
    tempo_setzen(j, karte / "Patch03", 0.0)
    gesehen = {}

    monkeypatch.setattr(j, "abspielen_datei", lambda pfad: _Spieler())

    def mische(ton, klick):
        gesehen["gemischt"] = (ton, klick)
        return ton

    monkeypatch.setattr(j, "mische_ton_und_klick", mische)

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        z = root.jamman_zustand
        assert warten(root, lambda: z.get("dauer")), "Wellenform nicht geladen"
        haken_an(root, "Klick hörbar")
        haken_an(root, "automatisch weiter")
        refs["Anhören"].invoke()
        assert warten(root, lambda: z.get("abschnitte")), "keine Kette gebaut"
        gesehen["abschnitte"] = list(z.get("abschnitte") or [])
        gesehen["plan"] = list(z.get("kette_tempo") or [])
        gesehen["gemischt_flag"] = bool(gesehen.get("gemischt"))
        gesehen["bpm_vorher"] = z.get("kette_tempo")
        # Jetzt ans Ende des ersten Abschnitts springen: der Beobachter muss
        # auf den nächsten Patch umschalten und dessen Tempo anzeigen.
        secs = z.get("abschnitte") or []
        z["t0"] = time.time() - secs[0][2] - 0.05
        assert warten(root, lambda: z.get("spielend") == secs[1][0]), (
            "kein Umschalten: %r" % (z.get("spielend"),))
        gesehen["felder_nachher"] = [
            w.get() for w in alle(root)
            if w.winfo_class() in ("Entry", "TEntry")]
        root.update()
        root.quit()

    fahre(j, lade_tk(), monkeypatch, ablauf, frist_ms=30000)

    assert gesehen.get("gemischt"), "Klick wurde nicht in die Kette gemischt"
    plan = gesehen.get("plan") or []
    assert [m.get("bpm") for m in plan] == [120.0, 90.0, 120.0], plan
    assert [m.get("schlaege") for m in plan] == [4, 3, 4], plan
    # Nach dem Wechsel stehen Tempo 90 und Taktart 3 im Fenster.
    felder = gesehen.get("felder_nachher") or []
    assert "90" in felder and "3" in felder, felder


def test_kleine_wellenform_laesst_sich_mit_der_maus_ziehen(
        tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = karte_bauen(j, tmp_path / "karte" / "JamManSoloXT",
                        anzahl=2, dauer=40.0)
    gesehen = {}
    monkeypatch.setattr(j, "abspielen_datei", lambda pfad: _Spieler())

    def ablauf(root):
        karte_und_patch(root, karte)
        z = root.jamman_zustand
        assert warten(root, lambda: z.get("dauer")), "Wellenform nicht geladen"
        bw = root.jamman_b_welle
        w = max(10, bw.winfo_width())
        d = float(z["dauer"])
        z["marke"] = 0.0
        bw.event_generate("<Button-1>", x=int(w * 0.7), y=5, when="now")
        root.update()
        gesehen["m1"] = float(z.get("marke") or 0)
        bw.event_generate("<B1-Motion>", x=int(w * 0.4), y=5, when="now")
        root.update()
        gesehen["m2"] = float(z.get("marke") or 0)
        bw.event_generate("<ButtonRelease-1>", x=int(w * 0.4), y=5, when="now")
        root.update()
        gesehen["d"] = d
        root.quit()

    fahre(j, lade_tk(), monkeypatch, ablauf, frist_ms=30000)
    d = gesehen["d"]
    assert abs(gesehen["m1"] / d - 0.7) < 0.1, gesehen
    assert abs(gesehen["m2"] / d - 0.4) < 0.1, gesehen
    assert gesehen["m2"] < gesehen["m1"], gesehen


def lade_tk():
    return pytest.importorskip("tkinter")
