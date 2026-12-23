"""Tempo messen: »gemessen« ist noch nicht »gespeichert« (23.12.2026).

Prüft am echten Fenster mit gefälschter mainloop:
- vor der Messung gibt es die Hinweis-Leiste nicht,
- nach der Messung steht der Wert im Feld, die Leiste ist sichtbar,
- »Zurück auf den alten Wert« stellt Feld und Zustand wieder her und
  nimmt die Leiste weg.

Die Messung selbst wird über beat_finden.finde gefälscht (kein WAV nötig).
"""
from __future__ import annotations

import importlib.util
import sys
import time
import wave
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"
HINWEIS = "Gemessen — noch nicht gespeichert."
ZURUECK = "Zurück auf den alten Wert"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_gui_test_253", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_gui_test_253"] = modul
    spec.loader.exec_module(modul)
    sys.path.insert(0, str(QUELLE.parent))
    modul.sprache_setzen("de")
    return modul


def kleine_karte(j, ziel):
    ziel.mkdir(parents=True, exist_ok=True)
    for nr in (1, 2):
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
            w.writeframes(b"\0" * (44100 * 2 * 2 // 2))
    return ziel


def _alle(w):
    for kind in w.winfo_children():
        yield kind
        yield from _alle(kind)


def _mit_text(wurzel, text):
    treffer = []
    for w in _alle(wurzel):
        ziel = getattr(w, "knopf_objekt", w)
        try:
            if str(ziel.cget("text")) == text:
                treffer.append(ziel)
        except Exception:
            pass
    return treffer


def test_messen_zeigt_ungespeichert_und_nimmt_zurueck(tmp_path, monkeypatch):
    j = lade_werkzeug()
    karte = kleine_karte(j, tmp_path / "karte")
    monkeypatch.setenv("JAMMAN_KEIN_UPDATE", "1")
    monkeypatch.setattr(j, "karten_kandidaten", lambda: [])

    class _KeinUSB:
        @staticmethod
        def finde_anschluesse():
            return []

    monkeypatch.setattr(j, "_greenglass", lambda: _KeinUSB())
    monkeypatch.setattr(j, "_TEMPO_PUFFER", str(tmp_path / "tempo-puffer.json"))

    import beat_finden
    monkeypatch.setattr(beat_finden, "finde", lambda *a, **k: {
        "bpm": 123.4, "takt": 4, "eins": 0.5, "phase_zuversicht": 0.5,
        "stille": False, "takt_vorschlag": 4, "takt_zuversicht": 0.1,
        "schlag": []})
    monkeypatch.setattr(beat_finden, "feines_tempo", lambda *a, **k: (123.4, None, 0))

    tk = pytest.importorskip("tkinter")
    gesehen = {}

    def fake_mainloop(self, *a, **k):
        try:
            self.update()
            zustand = self.jamman_zustand
            zustand["basis"] = str(karte)
            refs = self.jamman_regeln["knopf_refs"]
            self.jamman_knopf_zustand()
            refs["Neu einlesen"].invoke()
            self.update()
            listen = [w for w in _alle(self) if w.winfo_class() == "Listbox"]
            liste = max(listen, key=lambda x: x.size())
            liste.selection_set(0)
            liste.activate(0)
            liste.event_generate("<<ListboxSelect>>")
            self.update()
            # Das GUI plant metronom_patch_uebernehmen 80 ms später — im echten
            # Fenster ist das längst gelaufen, bevor jemand »Tempo messen« drückt.
            time.sleep(0.12)
            self.update()
            gesehen["vorher"] = len(_mit_text(self, HINWEIS))
            refs["Tempo messen"].invoke()
            self.update()
            gesehen["status"] = self.jamman_takt_status.cget("text")
            gesehen["sichtbar"] = [w.winfo_ismapped() for w in _mit_text(self, HINWEIS)]
            # BPM-Feld entweder über den aktuellen Fokus oder Text finden
            felder = [w for w in _alle(self) if w.winfo_class() in ("Entry", "TEntry")]
            werte = []
            for w in felder:
                try:
                    werte.append(str(w.get()))
                except Exception:
                    pass
            gesehen["werte"] = werte
            undo = _mit_text(self, ZURUECK)
            gesehen["undo"] = len(undo)
            gesehen["davor"] = bool(self.jamman_metronom.get("messung_davor"))
            if undo:
                undo[0].invoke()
                self.update()
            gesehen["nachher_hinweis"] = [w.winfo_ismapped()
                                          for w in _mit_text(self, HINWEIS)]
            gesehen["nachher_status"] = self.jamman_takt_status.cget("text")
            werte = []
            for w in felder:
                try:
                    werte.append(str(w.get()))
                except Exception:
                    pass
            gesehen["werte_nachher"] = werte
        finally:
            self.destroy()

    monkeypatch.setattr(tk.Tk, "mainloop", fake_mainloop)
    j.gui(None)
    try:
        griff = getattr(j, "_SPERR_GRIFF", None)
        if griff is not None:
            griff.close()
            j._SPERR_GRIFF = None
    except Exception:
        pass

    assert gesehen.get("vorher") == 0
    assert "123" in gesehen.get("status", "") or "123" in " ".join(gesehen.get("werte", []))
    assert gesehen.get("sichtbar") and True in gesehen["sichtbar"]
    assert gesehen.get("davor") is True
    assert "123.4" in gesehen.get("werte", [])
    assert "123.4" not in gesehen.get("werte_nachher", [])
    assert gesehen.get("undo") == 1
    assert gesehen.get("nachher_hinweis") in ([], [False])
    assert "Alter Wert wiederhergestellt" in gesehen.get("nachher_status", "")
