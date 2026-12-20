"""Regression: Vorgemerkt bleibt beim Vorspulen bis zum Ende stehen.

20.12.2026 (Julius): Patch 30 läuft, 31 ist vorgemerkt, dann wird in der
Wellenform vorgespult. Beim Vorspulen wird der Ton absichtlich 350 ms angehalten.
Der Wächter `spiel_ueberwachen` hielt diese Pause für das Ende und verbrauchte
die Vormerkung schon mitten im Sprung. Er wartet jetzt, solange
`zustand["spring_wecker"]` gesetzt ist.
"""
import sys
import time
import wave
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from test_gui_restliche_2026_12_20 import (
    alle, fahre, grund, karte_und_patch, lade_werkzeug)


def karte_bauen(j, ziel, anzahl=4, dauer=20.0):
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


def test_vormerkung_wartet_nach_dem_vorspulen_bis_zum_ende(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = karte_bauen(j, tmp_path / "karte" / "JamManSoloXT")
    tk = pytest.importorskip("tkinter")
    gesehen = {}

    # Kein echter Ton im Test: Der Ersatzspieler „läuft“ bis zum terminate().
    # Sonst beendet sich aplay in der CI (kein Audiogerät) sofort, und der Test
    # würde den Sprungpfad gar nicht durchlaufen.
    class _Spieler:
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

    monkeypatch.setattr(j, "abspielen_datei", lambda pfad: _Spieler())

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Anhören"].invoke()

        def vormerken():
            felder = [w.feld_objekt for w in alle(root)
                      if getattr(w, "ist_feld", False)]
            ziel = [f for f in felder if f._breite == 64]
            ziel[0].eingabe.delete(0, "end")
            ziel[0].eingabe.insert(0, "3")
            btns = [w.knopf_objekt for w in alle(root)
                    if getattr(w, "ist_knopf", False)
                    and str(w.knopf_objekt.cget("text")).startswith("Als nächstes")]
            btns[0].invoke()
            gesehen["vorgemerkt"] = root.jamman_zustand.get("vorgemerkt")
            root.after(200, spulen)

        def spulen():
            gesehen["t_klick"] = time.time()
            btns = [w.knopf_objekt for w in alle(root)
                    if getattr(w, "ist_knopf", False)
                    and str(w.knopf_objekt.cget("text")).strip() == "10 s ▶▶"]
            assert btns, "Spulknopf nicht gefunden"
            btns[0].invoke()
            gesehen["spring_ziel"] = root.jamman_zustand.get("spring_ziel")
            gesehen["marke_nach_klick"] = root.jamman_zustand.get("marke")
            root.after(200, beobachte)

        def beobachte():
            z = root.jamman_zustand
            gesehen.setdefault("verlauf", []).append(
                (round(time.time() - gesehen["t0"], 2), z.get("spielend")))
            if z.get("spielend") == 3:
                gesehen["ende"] = 3
                gesehen["t_ende"] = time.time()
                root.after(100, root.quit)
                return
            if time.time() - gesehen["t0"] > 16:
                root.quit()
                return
            root.after(100, beobachte)

        gesehen["t0"] = time.time()
        root.after(150, vormerken)

    fahre(j, tk, monkeypatch, ablauf, frist_ms=20000)
    assert gesehen.get("vorgemerkt") == 3
    assert gesehen.get("spring_ziel") and gesehen["spring_ziel"] > 5
    assert gesehen.get("ende") == 3, gesehen.get("verlauf", [])[-5:]
    # Nicht während der 350-ms-Sprungpause (vorher 0,3 s nach dem Klick),
    # sondern erst nach dem Ende des Sprungziels (~10 s).
    assert gesehen["t_ende"] - gesehen["t_klick"] > 1.0


def test_nach_start_mit_vormerkung_ist_der_knopf_wieder_normal(tmp_path, monkeypatch):
    """Der Start leert die Vormerkung — der Knopf muß das auch zeigen."""
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = karte_bauen(j, tmp_path / "karte" / "JamManSoloXT")

    class _Spieler:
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

    monkeypatch.setattr(j, "abspielen_datei", lambda pfad: _Spieler())
    tk = pytest.importorskip("tkinter")
    gesehen = {}

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Anhören"].invoke()
        z = root.jamman_zustand

        def vormerken():
            felder = [w.feld_objekt for w in alle(root)
                      if getattr(w, "ist_feld", False)]
            ziel = [f for f in felder if f._breite == 64]
            ziel[0].eingabe.delete(0, "end")
            ziel[0].eingabe.insert(0, "3")
            btns = [w.knopf_objekt for w in alle(root)
                    if getattr(w, "ist_knopf", False)
                    and str(w.knopf_objekt.cget("text")).startswith("Als nächstes")]
            btns[0].invoke()
            gesehen["vorher_zustand"] = z.get("vorgemerkt")
            gesehen["vorher_text"] = str(btns[0].cget("text"))
            refs["Anhören"].invoke()
            gesehen["nachher_zustand"] = z.get("vorgemerkt")
            gesehen["nachher_text"] = str(btns[0].cget("text"))
            root.quit()

        root.after(250, vormerken)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("vorher_zustand") == 3, gesehen
    assert "vorgemerkt" in gesehen.get("vorher_text", ""), gesehen
    assert gesehen.get("nachher_zustand") is None, gesehen
    assert not gesehen.get("nachher_text", "").startswith("vorgemerkt"), (
        "Alte Anzeige steht nach dem Start weiter: %r (Zustand %r)"
        % (gesehen.get("nachher_text"), gesehen.get("nachher_zustand")))
