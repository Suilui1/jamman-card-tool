"""Echter Kartenleser-Weg: »Datei aufs Pedal« (23.12.2026).

Anlass: Thomas (#96) meldete, mit 3.145.248 funktioniere der USB-Weg,
»Datei aufs Pedal« mit der Karte im Kartenleser tue nach der Dateiauswahl
aber nichts. Der bisherige Test (test_schreibweg_2026_12_20) ersetzte
frage_aufs_pedal und frage_lautstaerke durch feste Rueckgaben und schrieb
in eine Kopie (/karte/). Hier laufen die echten Dialoge, und im Dialog
wird »Karte im Laufwerk« gewaehlt (Ziel »karte«, keine Kopie).
"""
from __future__ import annotations

import importlib.util
import math
import sys
import time
import wave
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_schreibweg_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_schreibweg_test"] = modul
    spec.loader.exec_module(modul)
    sys.path.insert(0, str(QUELLE.parent))
    modul.sprache_setzen("de")
    return modul


def kleine_karte(j, ziel):
    """Zwei Patches mit den eigenen XML-Helfern des Werkzeugs."""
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


def ton_wav(pfad):
    """1 s Sinuston — Stille wird bei der Umwandlung abgelehnt."""
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(44100)
        rahmen = bytearray()
        for i in range(44100):
            wert = int(8000 * math.sin(2 * math.pi * 440 * i / 44100))
            rahmen += wert.to_bytes(2, "little", signed=True) * 2
        w.writeframes(rahmen)


def alle(w):
    for kind in w.winfo_children():
        yield kind
        yield from alle(kind)


def test_datei_aufs_pedal_schreibt_in_die_kopie(tmp_path, monkeypatch):
    j = lade_werkzeug()
    karte = kleine_karte(j, tmp_path / "vol" / "JamManSoloXT")
    ton = tmp_path / "testton.wav"
    ton_wav(ton)

    monkeypatch.setenv("JAMMAN_KEIN_UPDATE", "1")
    monkeypatch.setattr(j, "EINSTELLUNG_DATEI",
                        str(tmp_path / "einstellungen.cnf"))
    monkeypatch.setattr(j, "karten_kandidaten", lambda: [])

    class _KeinUSB:
        @staticmethod
        def finde_anschluesse():
            return []

    monkeypatch.setattr(j, "_greenglass", lambda: _KeinUSB())
    monkeypatch.setattr(j, "datei_waehlen", lambda *a, **k: str(ton))
    monkeypatch.setattr(j, "frage_ja_nein", lambda *a, **k: False)

    tk = pytest.importorskip("tkinter")
    from tkinter import messagebox
    fehler = []
    monkeypatch.setattr(messagebox, "showinfo", lambda *a, **k: None)
    monkeypatch.setattr(messagebox, "showwarning", lambda *a, **k: None)
    monkeypatch.setattr(messagebox, "showerror",
                        lambda *a, **k: fehler.append(a))

    tk = pytest.importorskip("tkinter")
    echt = tk.Tk.mainloop
    zustand = {}

    def mainloop_mit_ablauf(self, *a, **k):
        def start():
            try:
                self.jamman_zustand["basis"] = str(karte)
                refs = self.jamman_regeln["knopf_refs"]
                self.jamman_knopf_zustand()
                refs["Neu einlesen"].invoke()

                def listen():
                    hilfs = [w for w in alle(self)
                             if w.winfo_class() == "Listbox"]
                    return max(hilfs, key=lambda x: x.size())

                liste = listen()
                zustand["vorher"] = liste.size()
                liste.selection_set(0)
                liste.activate(0)
                liste.event_generate("<<ListboxSelect>>")
                self.jamman_knopf_zustand()
                zustand["stand"] = refs["Datei aufs Pedal"].cget("state")
                def klicke():
                    try:
                        for w in self.winfo_children():
                            if w.winfo_class() != "Toplevel": continue
                            # 23.12.2026: Das »Bearbeiten«-Fenster ist ein
                            # verborgener Toplevel und kein Dialog.
                            if not w.winfo_viewable(): continue
                            titel = str(w.title())
                            kinder = list(alle(w))
                            if titel == "Aufspielen":
                                for x in kinder:
                                    if x.winfo_class() == "Radiobutton" and "Karte im Laufwerk" in str(x.cget("text")):
                                        x.invoke()
                                for x in kinder:
                                    k = getattr(x, "knopf_objekt", x)
                                    if getattr(x, "ist_knopf", False) and str(k.cget("text")) == "Aufspielen":
                                        k.invoke()
                            elif titel.startswith("Lautstärke"):
                                for x in kinder:
                                    k = getattr(x, "knopf_objekt", x)
                                    if getattr(x, "ist_knopf", False) and str(k.cget("text")) == "Diesen Patch ändern":
                                        k.invoke()
                            break
                    except Exception:
                        import traceback; traceback.print_exc()
                    self.after(80, klicke)
                self.after(80, klicke)
                refs["Datei aufs Pedal"].invoke()
                zustand["t0"] = time.time()
                self.after(200, lambda: pruefen(self))
            except Exception:
                import traceback
                traceback.print_exc()
                self.quit()

        def pruefen(fenster):
            if time.time() - zustand.get("t0", 0) > 120:
                fenster.quit()
                return
            hilfs = [w for w in alle(fenster) if w.winfo_class() == "Listbox"]
            groesse = max(x.size() for x in hilfs) if hilfs else -1
            if groesse != zustand.get("vorher"):
                zustand["nachher"] = groesse
                fenster.quit()
                return
            fenster.after(200, lambda: pruefen(fenster))

        self.after(500, start)
        echt(self, *a, **k)

    monkeypatch.setattr(tk.Tk, "mainloop", mainloop_mit_ablauf)
    j.gui(None)
    try:
        rest = tk._default_root
        if rest is not None:
            rest.destroy()
    except Exception:
        pass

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

    assert zustand.get("stand") == "normal"
    assert zustand.get("vorher") == 2
    assert zustand.get("nachher") == 3
    assert not fehler, str(fehler[:2])[:800]
    assert len([d for d in karte.iterdir() if d.name.startswith("Patch")]) == 3
