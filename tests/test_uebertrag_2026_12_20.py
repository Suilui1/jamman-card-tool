"""Tests für das Übertragen eines Patches in den anderen USB-Speicher."""
from __future__ import annotations

import importlib.util
import shutil
import sys
import time
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_uebertrag_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


class UsbDateiAttrappe:
    """USB-Dateibaum auf tmp_path: gleiche Methoden wie Greenglass."""

    class Abgebrochen(Exception):
        pass

    def __init__(self, wurzel):
        self.wurzel = Path(wurzel)
        self.wurzel.mkdir(parents=True, exist_ok=True)
        self.geschrieben = []
        self.fehler_nach = None
        self.lese_fehler_nach = None
        self.gelesen = 0

    def _p(self, pfad):
        return self.wurzel / str(pfad).lstrip("/")

    def ordner(self, pfad):
        q = self._p(pfad)
        return ([x.name for x in sorted(q.iterdir()) if x.is_file()],
                [x.name for x in sorted(q.iterdir()) if x.is_dir()])

    def info(self, pfad, ist_ordner=False):
        q = self._p(pfad)
        return {"groesse": q.stat().st_size if q.is_file() else 0,
                "existiert": q.exists()}

    def lies_datei(self, pfad, stopp=None, hoechstens=None, melden=None):
        if stopp is not None and stopp():
            raise self.Abgebrochen()
        if self.lese_fehler_nach is not None and self.gelesen >= self.lese_fehler_nach:
            raise OSError("Lesefehler im Test")
        self.gelesen += 1
        daten = self._p(pfad).read_bytes()
        if melden is not None:
            melden(len(daten), len(daten))
        return daten

    def erstelle_ordner(self, pfad):
        self._p(pfad).mkdir(parents=True, exist_ok=True)

    def schreibe_datei(self, pfad, daten, stopp=None, fortschritt=None):
        if stopp is not None and stopp():
            raise self.Abgebrochen()
        if self.fehler_nach is not None and len(self.geschrieben) >= self.fehler_nach:
            raise OSError("Schreibfehler im Test")
        q = self._p(pfad)
        q.parent.mkdir(parents=True, exist_ok=True)
        q.write_bytes(daten)
        self.geschrieben.append(pfad)
        if fortschritt is not None:
            fortschritt(len(daten), len(daten))

    def loesche(self, pfad, ist_ordner=False, rekursiv=True):
        q = self._p(pfad)
        if not q.exists():
            raise FileNotFoundError(q)
        if q.is_dir():
            shutil.rmtree(q)
        else:
            q.unlink()


def _kleiner_patch(wurzel):
    (wurzel / "PhraseA").mkdir(parents=True, exist_ok=True)
    (wurzel / "patch.xml").write_bytes(b"<patch>Wildflower</patch>")
    (wurzel / "PhraseA" / "phrase.xml").write_bytes(b"<phrase/>")
    (wurzel / "PhraseA" / "phrase.wav").write_bytes(b"RIFF" + b"\0" * 1000)


def test_uebertragen_kopiert_bitgleich_und_laesst_quelle_stehen(tmp_path):
    j = lade_werkzeug()
    g = UsbDateiAttrappe(tmp_path)
    quelle = "/intern/JamManSoloXT/Patch19"
    ziel = "/sd/JamManSoloXT/Patch35"
    _kleiner_patch(tmp_path / quelle.lstrip("/"))
    gesehen = []

    anzahl = j._patch_uebertragen(
        g, quelle, ziel, fortschritt=lambda a, t: gesehen.append((a, t)))

    assert anzahl == 3
    for name in ("patch.xml", "PhraseA/phrase.xml", "PhraseA/phrase.wav"):
        assert (tmp_path / ziel.lstrip("/") / name).read_bytes() == (
            tmp_path / quelle.lstrip("/") / name).read_bytes()
    assert (tmp_path / quelle.lstrip("/")).is_dir()
    assert gesehen and gesehen[-1][0] == 1.0


def test_uebertragen_raeumt_den_zielplatz_beim_schreibfehler(tmp_path):
    j = lade_werkzeug()
    g = UsbDateiAttrappe(tmp_path)
    quelle = "/intern/JamManSoloXT/Patch19"
    ziel = "/sd/JamManSoloXT/Patch35"
    _kleiner_patch(tmp_path / quelle.lstrip("/"))
    original = (tmp_path / quelle.lstrip("/") / "PhraseA" / "phrase.wav").read_bytes()
    g.fehler_nach = 1

    with pytest.raises(OSError):
        j._patch_uebertragen(g, quelle, ziel)

    assert not (tmp_path / ziel.lstrip("/")).exists()
    assert (tmp_path / quelle.lstrip("/") / "PhraseA" / "phrase.wav").read_bytes() == original


def test_aufs_laufwerk_kopiert_bitgleich_fuer_die_karte_im_leser(tmp_path):
    j = lade_werkzeug()
    g = UsbDateiAttrappe(tmp_path)
    quelle = "/intern/JamManSoloXT/Patch19"
    _kleiner_patch(tmp_path / quelle.lstrip("/"))
    ziel = tmp_path / "sd" / "JamManSoloXT" / "Patch35"
    gesehen = []

    anzahl = j._patch_aufs_laufwerk(
        g, quelle, str(ziel), fortschritt=lambda a, t: gesehen.append((a, t)))

    assert anzahl == 3
    for name in ("patch.xml", "PhraseA/phrase.xml", "PhraseA/phrase.wav"):
        assert (ziel / name).read_bytes() == (
            tmp_path / quelle.lstrip("/") / name).read_bytes()
    assert gesehen and gesehen[-1][0] == 1.0
    assert not list(ziel.rglob("*.part"))


def test_aufs_laufwerk_raeumt_beim_lesefehler_den_zielplatz(tmp_path):
    j = lade_werkzeug()
    g = UsbDateiAttrappe(tmp_path)
    quelle = "/intern/JamManSoloXT/Patch19"
    _kleiner_patch(tmp_path / quelle.lstrip("/"))
    ziel = tmp_path / "sd" / "JamManSoloXT" / "Patch35"
    g.lese_fehler_nach = 1

    with pytest.raises(OSError):
        j._patch_aufs_laufwerk(g, quelle, str(ziel))

    assert not ziel.exists()
    assert (tmp_path / quelle.lstrip("/")).is_dir()


def test_lokale_karte_bevorzugt_die_im_hauptfenster_offene(tmp_path, monkeypatch):
    j = lade_werkzeug()
    a, b = tmp_path / "karte_a", tmp_path / "karte_b"
    a.mkdir(); b.mkdir()
    monkeypatch.setattr(j, "karten_kandidaten",
                        lambda: [(str(a), 2, "a"), (str(b), 3, "b")])
    monkeypatch.setattr(j, "karte_pruefen", lambda p: p)
    assert j._lokale_karte_fuer_uebertragung(str(b)) == str(b)
    assert j._lokale_karte_fuer_uebertragung(str(tmp_path / "weg")) == str(a)


def test_dialog_sperrt_belegten_platz_und_wechselt_die_beschriftung():
    tk = pytest.importorskip("tkinter")
    j = lade_werkzeug()
    root = tk.Tk()
    root.withdraw()

    def alle(w):
        for kind in w.winfo_children():
            yield kind
            yield from alle(kind)

    def phase():
        top = next(w for w in root.winfo_children() if isinstance(w, tk.Toplevel))
        kinder = list(alle(top))
        feld = next(w for w in kinder if w.winfo_class() == "Entry")
        knopf = next(w.knopf_objekt for w in kinder
                     if getattr(w, "knopf_objekt", None) is not None
                     and "Auf Patch35 kopieren" in w.knopf_objekt.cget("text"))
        assert str(knopf.cget("state")) == "normal"
        # Der Knopf darf die Beschriftung nicht abschneiden (20.12.2026:
        # „Auf Patch35 kopieren“ stand als „Patch35 kopier“ da).
        from tkinter import font as tkfont
        schrift = tkfont.nametofont("TkDefaultFont")
        for beschriftung in ("Auf Patch35 kopieren", "Auf Patch36 verschieben"):
            assert schrift.measure(beschriftung) + 20 <= knopf._breite, (
                beschriftung, schrift.measure(beschriftung), knopf._breite)

        feld.delete(0, "end")
        feld.insert(0, "19")
        assert str(knopf.cget("state")) == "disabled"
        texte = [str(w.cget("text")) for w in kinder if w.winfo_class() == "Label"]
        assert any("belegt" in t and "shiva2-26" in t for t in texte)

        feld.delete(0, "end")
        feld.insert(0, "Patch36")
        assert str(knopf.cget("state")) == "normal"
        assert knopf.cget("text") == "Auf Patch36 kopieren"
        verschieben = next(w for w in kinder if w.winfo_class() == "Radiobutton"
                           and "Verschieben" in str(w.cget("text")))
        verschieben.invoke()
        assert knopf.cget("text") == "Auf Patch36 verschieben"
        knopf.invoke()

    try:
        root.after(150, phase)
        wert = j.frage_patch_uebertragen(
            root, "Patch19", "Wildflower", "intern", "sd",
            {"Patch19": "shiva2-26"}, "Patch35")
    finally:
        root.destroy()
    assert wert == ("Patch36", True)


def test_nutzerweg_ueber_kontextmenue_dialog_und_echte_kopie(tmp_path, monkeypatch):
    """Der Weg, den ein Nutzer im USB-Fenster geht — ohne direkt anzurufen.

    Hauptfensterzustand mit Karte im Leser, USB-Fenster mit Testgerät:
    Patch19 auswählen, den Rechtsklickmenü-Eintrag drücken, im Dialog den
    belegten Platz und „Verschieben“ prüfen, dann „Auf Patch03 kopieren“
    drücken und die Dateien kontrollieren.
    """
    tk = pytest.importorskip("tkinter")
    j = lade_werkzeug()
    g = UsbDateiAttrappe(tmp_path / "usb")
    _kleiner_patch(tmp_path / "usb" / "intern" / "JamManSoloXT" / "Patch19")
    lokal = tmp_path / "sd" / "JamManSoloXT"
    for nummer, name in ((1, "Alt Eins"), (2, "Alt Zwei")):
        (lokal / ("Patch%02d" % nummer)).mkdir(parents=True)
        (lokal / ("Patch%02d" % nummer) / "patch.xml").write_text(
            "<PatchName>%s</PatchName>" % name, encoding="utf-8")
    root = tk.Tk()
    root.withdraw()
    root.jamman_zustand = {"basis": str(lokal)}
    root.report_callback_exception = lambda *a: fehler.append(
        "".join(__import__("traceback").format_exception(*a)))
    fehler = []
    vorher = dict(j._USB_FENSTER)
    j._USB_FENSTER.clear()
    f = None

    def alle(w):
        for kind in w.winfo_children():
            yield kind
            yield from alle(kind)

    def pumpe(bedingung, sekunden=12):
        ende = time.time() + sekunden
        while time.time() < ende:
            root.update()
            if bedingung():
                return True
            time.sleep(0.02)
        return False

    try:
        monkeypatch.setitem(j._USB_GERAET, "obj", None)
        monkeypatch.setattr(j, "_geraet_holen", lambda *a, **k: g)
        monkeypatch.setattr(j, "_geraet_schliessen", lambda *a, **k: None)
        monkeypatch.setattr(j, "karten_kandidaten",
                            lambda: [(str(tmp_path / "sd"), 2, "SD")])
        monkeypatch.setattr(j, "karte_pruefen", lambda p: str(lokal))

        def pedal_lesen(geraet, speicher, fortschritt=None):
            if speicher == "sd":
                raise RuntimeError(j.T("Im Pedal steckt keine Karte."))
            return ("/intern/JamManSoloXT",
                    [("Patch19", "Wildflower-Gebiss", 0, 0.0,
                      "sofort", "loop", "loop")])

        monkeypatch.setattr(j, "_pedal_lesen", pedal_lesen)
        j._usb_fenster_bauen(root, object())
        f = j._USB_FENSTER.get("fenster")
        assert f is not None

        def liste_bereit():
            listen = [w for w in alle(f) if isinstance(w, tk.Listbox)]
            return bool(listen and max(x.size() for x in listen) > 0
                        and not j._USB_FENSTER.get("laeuft"))

        assert pumpe(liste_bereit), "USB-Liste kam nicht"
        liste = max([w for w in alle(f) if isinstance(w, tk.Listbox)],
                    key=lambda x: x.size())
        liste.selection_set(0)
        liste.event_generate("<<ListboxSelect>>")
        root.update()

        menue = next(
            w for w in alle(f) if isinstance(w, tk.Menu)
            and any(str(w.entrycget(i, "label"))
                    == "Ganze Kopie ins Hauptfenster holen …"
                    for i in range(w.index("end") + 1)))
        labels = [str(menue.entrycget(i, "label"))
                  for i in range(menue.index("end") + 1)]
        assert "Auf die SD-Karte übertragen" in labels
        idx = labels.index("Auf die SD-Karte übertragen")
        zustand = {}

        def dialog_steuern(versuche=60):
            tops = [w for w in alle(root)
                    if isinstance(w, tk.Toplevel)
                    and w.title() == "Auf die SD-Karte übertragen"]
            if not tops:
                if versuche <= 0:
                    fehler.append("Dialog erschien nicht")
                    return
                root.after(50, lambda: dialog_steuern(versuche - 1))
                return
            top = tops[0]
            try:
                kinder = list(alle(top))
                feld = next(w for w in kinder if w.winfo_class() == "Entry")
                zustand["anfang"] = feld.get()
                knopf = next(w.knopf_objekt for w in kinder
                             if getattr(w, "knopf_objekt", None) is not None
                             and "Auf Patch" in str(w.knopf_objekt.cget("text")))
                from tkinter import font as tkfont
                schrift = tkfont.nametofont("TkDefaultFont")
                for text in ("Auf Patch03 kopieren", "Auf Patch03 verschieben"):
                    assert schrift.measure(text) + 20 <= knopf._breite
                zustand["knopf_anfang"] = knopf.cget("text")
                feld.delete(0, "end")
                feld.insert(0, "1")
                root.update()
                zustand["gesperrt"] = str(knopf.cget("state"))
                feld.delete(0, "end")
                feld.insert(0, "3")
                root.update()
                verschieben = next(
                    w for w in kinder if w.winfo_class() == "Radiobutton"
                    and "Verschieben" in str(w.cget("text")))
                verschieben.invoke()
                root.update()
                zustand["verschieben"] = knopf.cget("text")
                kopieren = next(
                    w for w in kinder if w.winfo_class() == "Radiobutton"
                    and "Kopieren" in str(w.cget("text")))
                kopieren.invoke()
                root.update()
                knopf.invoke()
            except Exception:
                import traceback
                fehler.append(traceback.format_exc())
                try:
                    top.destroy()
                except Exception:
                    pass

        def notaus_fall():
            fehler.append("Dialogsteuerung kam nicht zum Ende")
            try:
                root.destroy()
            except Exception:
                pass

        notaus = root.after(12000, notaus_fall)
        root.after(50, dialog_steuern)
        menue.invoke(idx)
        root.after_cancel(notaus)
        root.update()
        assert not fehler, fehler[0]
        assert zustand["anfang"] == "Patch03"
        assert zustand["knopf_anfang"] == "Auf Patch03 kopieren"
        assert zustand["gesperrt"] == "disabled"
        assert zustand["verschieben"] == "Auf Patch03 verschieben"

        def fertig():
            return any("Fertig: Patch19 → SD-Karte" in str(w.cget("text"))
                       for w in alle(f) if w.winfo_class() == "Label")

        assert pumpe(fertig), "Erfolgsmeldung kam nicht"
        ziel = lokal / "Patch03"
        assert (ziel / "patch.xml").read_bytes() == (
            tmp_path / "usb" / "intern" / "JamManSoloXT" / "Patch19" / "patch.xml"
        ).read_bytes()
        assert (ziel / "PhraseA" / "phrase.wav").is_file()
        assert (tmp_path / "usb" / "intern" / "JamManSoloXT" / "Patch19").is_dir()
        assert j._USB_FENSTER["wahl"].get() == "intern"
        assert not j._USB_FENSTER.get("laeuft")
    finally:
        try:
            for kind in root.winfo_children():
                if isinstance(kind, tk.Toplevel):
                    kind.destroy()
        except Exception:
            pass
        j._USB_FENSTER.clear()
        j._USB_FENSTER.update(vorher)
        try:
            root.destroy()
        except Exception:
            pass
