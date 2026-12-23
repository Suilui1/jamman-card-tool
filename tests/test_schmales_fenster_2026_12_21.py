"""Schmales Fenster (1000 pt): alle Spalten und Kästchen müssen passen.

Anlaß 21.12.2026 (Bausperre): Beim Zusammenschieben auf ~1000 pt war
„automatisch weiter“ abgeschnitten und der Tempo-Kopf samt Werten gekürzt.
Ursache: spalten_punkte konnte nur auffüllen, nicht schrumpfen; die drei
Kästchen lagen in derselben pack-Zeile wie der lange Patchtext.
"""
import importlib.util
import pathlib
import sys

import pytest

QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade():
    name = "jamman_schmales_fenster"
    if name in sys.modules:
        return sys.modules[name]
    spez = importlib.util.spec_from_file_location(name, QUELLE)
    modul = importlib.util.module_from_spec(spez)
    sys.modules[name] = modul
    spez.loader.exec_module(modul)
    return modul


class Messschrift:
    def measure(self, text):
        return len(str(text)) * 7


def test_spalten_werden_bei_schmalem_fenster_verkleinert():
    j = lade()
    kopf = ["Platz", "Name", "Dauer", "Ende", "Wiedergabe", "Tempo ", "Rhythmus"]
    felder = [("Patch01", "Ein ziemlich langer Patch-Name", "9:11.8",
               "fade", "loop ↺", "120 BPM", "ohne"),
              ("Patch200", "x", "0:00.9", "sofort", "single",
               "95 BPM", "klick")]
    ziele = j.spalten_punkte(felder, Messschrift(), kopf, gesamt=996)
    assert ziele[-1] < 996, "letzte Spalte ragt aus dem 996-pt-Fenster"
    kopfzeile = j.zeile_punkte(kopf, ziele, Messschrift())
    assert "Tempo" in kopfzeile and "Rhythmus" in kopfzeile
    assert "…" not in kopfzeile, "Kopfzeile wurde bei 996 pt gekürzt"


def test_kaestchen_sind_bei_1000_pt_sichtbar():
    j = lade()
    tkinter = pytest.importorskip("tkinter")

    fehler = []
    echt = tkinter.Tk.mainloop

    def suche(w, teil):
        try:
            if teil in str(w.cget("text")):
                return w
        except Exception:
            pass
        for kind in w.winfo_children():
            treffer = suche(kind, teil)
            if treffer is not None:
                return treffer
        return None

    def fake_mainloop(self, *a, **k):
        self.update()
        self.geometry("1000x900")
        # 23.12.2026: Die Kästchen leben jetzt im Bearbeiten-Fenster.
        for _w in self.winfo_children():
            if _w.winfo_class() == "Toplevel":
                try:
                    _w.deiconify()
                    _w.geometry("1000x900")
                except Exception:
                    pass
        self.update_idletasks()
        self.update()
        for text in ("beim Start sichern", "Hinweise beim Überfahren",
                     "automatisch weiter"):
            w = suche(self, text)
            if w is None:
                fehler.append("nicht gefunden: " + text)
                continue
            if not w.winfo_ismapped():
                fehler.append("nicht sichtbar: " + text)
            _top = w.winfo_toplevel()
            if w.winfo_rootx() + w.winfo_width() > _top.winfo_rootx() + _top.winfo_width() + 1:
                fehler.append("abgeschnitten: " + text)
        self.destroy()

    j.sprache_setzen("de")
    j.karten_kandidaten = lambda: []
    tkinter.Tk.mainloop = fake_mainloop
    try:
        j.gui(None)
    finally:
        tkinter.Tk.mainloop = echt
        try:
            tkinter._default_root = None
        except Exception:
            pass
        try:
            griff = getattr(j, "_SPERR_GRIFF", None)
            if griff is not None:
                griff.close()
                j._SPERR_GRIFF = None
        except Exception:
            pass
    assert not fehler, fehler
