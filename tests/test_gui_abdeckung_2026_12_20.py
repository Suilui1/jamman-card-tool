"""GUI-Abdeckung: der Handler »Tempo messen« (20.12.2026).

Anlaß: `gui` war die größte Coverage-Lücke. Der größte nie ausgeführte
Handler darin war `eins_finden` (»Tempo messen«, 154 fehlende Anweisungen).
Dieser Test baut das Hauptfenster mit gefälschter mainloop auf, lädt eine
kleine selbst erzeugte Karte (zwei stille Patches) und drückt den Knopf.
Der stille Patch muss bei »Keine Anschläge gefunden« landen, nicht abstürzen.
"""
from __future__ import annotations

import importlib.util
import sys
import time
import wave
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_gui_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_gui_test"] = modul
    spec.loader.exec_module(modul)
    sys.path.insert(0, str(QUELLE.parent))      # beat_finden importierbar
    modul.sprache_setzen("de")
    return modul


def kleine_karte(j, ziel):
    """Zwei stille Patches mit den eigenen XML-Helfern des Werkzeugs."""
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


def test_tempo_messen_erreicht_den_handler(tmp_path, monkeypatch):
    j = lade_werkzeug()
    karte = kleine_karte(j, tmp_path / "karte")
    monkeypatch.setenv("JAMMAN_KEIN_UPDATE", "1")
    monkeypatch.setattr(j, "karten_kandidaten", lambda: [])

    class _KeinUSB:
        @staticmethod
        def finde_anschluesse():
            return []

    # Ohne Karte öffnet gui() nach 400 ms von selbst das USB-Fenster, wenn
    # Anschlüsse da sind. Das tat es am 20.12. mit dem echten Pedal und ließ
    # den seriellen Anschluss für den Rest der Suite belegt.
    monkeypatch.setattr(j, "_greenglass", lambda: _KeinUSB())
    monkeypatch.setattr(j, "_TEMPO_PUFFER", str(tmp_path / "tempo-puffer.json"))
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

            def alle(w):
                for kind in w.winfo_children():
                    yield kind
                    yield from alle(kind)

            listen = [w for w in alle(self) if w.winfo_class() == "Listbox"]
            liste = max(listen, key=lambda x: x.size())
            gesehen["zeilen"] = liste.size()
            liste.selection_set(0)
            liste.activate(0)
            self.update()
            liste.event_generate("<<ListboxSelect>>")
            self.update()
            self.jamman_knopf_zustand()
            gesehen["stand"] = refs["Tempo messen"].cget("state")
            refs["Tempo messen"].invoke()
            self.update()
            gesehen["text"] = self.jamman_takt_status.cget("text")

            # Auch den Wiedergabe-Weg (»Anhören« → abspielen, »Stopp«) drücken.
            # Auf der stillen Testkarte gibt es keinen Ton; der Weg muss trotzdem
            # durchlaufen, ohne Ausnahme.
            refs["Anhören"].invoke()
            self.update()
            for _ in range(5):
                self.update()
                time.sleep(0.01)
            gesehen["anhoeren_stand"] = refs["Anhören"].cget("state")
            refs["Stopp"].invoke()
            self.update()
        finally:
            self.destroy()

    monkeypatch.setattr(tk.Tk, "mainloop", fake_mainloop)
    j.gui(None)

    # Die Instanzsperre haelt einen offenen Dateigriff; das geladene Modul
    # bleibt in sys.modules. Ohne Freigabe scheitert das naechste gui()
    # im selben Prozess mit »laeuft bereits«.
    try:
        griff = getattr(j, "_SPERR_GRIFF", None)
        if griff is not None:
            griff.close()
            j._SPERR_GRIFF = None
    except Exception:
        # Beim Aufraeumen nach einem Fehler ist der Griff vielleicht schon zu.
        pass

    assert gesehen.get("zeilen") == 2
    assert gesehen.get("stand") == "normal"
    assert "Keine Anschläge gefunden" in gesehen.get("text", "")
    assert gesehen.get("anhoeren_stand") == "normal"
