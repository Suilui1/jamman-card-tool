"""Gui-Handler-Tests, erster Satz (20.12.2026).

- `fassung_im_hintergrund`: Updateprüfung im Thread + after-Timer
  (`lauf`, `nachsehen`) — mit gefaktem `fassung_pruefen`.
- `selbsttest_starten`: Knopf »Selbsttest …« startet den Auftrag im Thread,
  `warten` holt den Bericht (`arbeit`, `warten`).
- `_selbsttest_nach_update`: nach einem Update einmal automatisch
  (`nachsehen`), per Einstellung.
- Mausrad: `rad` + der entprellte `anwenden`-Rückruf (JAMMAN_MAUSRAD=1).
- Schmale Bildschirme: `_status_in_titel` (KNAPP=True).
"""
from __future__ import annotations

import importlib.util
import sys
import time
import traceback
import wave
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_restliche_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_restliche_test"] = modul
    spec.loader.exec_module(modul)
    sys.path.insert(0, str(QUELLE.parent))
    modul.sprache_setzen("de")
    return modul


class _KeinUSB:
    @staticmethod
    def finde_anschluesse():
        return []


def alle(w):
    for kind in w.winfo_children():
        yield kind
        yield from alle(kind)


def grund(j, monkeypatch, tmp_path):
    """Gemeinsame Isolation: eigenes HOME, keine Karte, kein USB, kein echtes Update."""
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("JAMMAN_KEIN_UPDATE", "1")
    monkeypatch.setattr(j, "karten_kandidaten", lambda: [])
    monkeypatch.setattr(j, "_greenglass", lambda: _KeinUSB())


def schluessel_freigeben(j):
    try:
        griff = getattr(j, "_SPERR_GRIFF", None)
        if griff is not None:
            griff.close()
            j._SPERR_GRIFF = None
    except Exception:
        pass


def fahre(j, tk, monkeypatch, ablauf, frist_ms=15000):
    """Ruft gui(None) in echter Tk-mainloop; ablauf(root) richtet alles ein."""
    echt = tk.Tk.mainloop

    def umhuellung(self, *a, **k):
        def start():
            try:
                ablauf(self)
            except Exception:
                traceback.print_exc()
                self.quit()

        self.after(50, start)
        self.after(frist_ms, self.quit)
        echt(self, *a, **k)

    monkeypatch.setattr(tk.Tk, "mainloop", umhuellung)
    try:
        j.gui(None)
    finally:
        try:
            if tk._default_root is not None:
                tk._default_root.destroy()
        except Exception:
            pass
        schluessel_freigeben(j)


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


def test_update_pruefung_meldet_neue_fassung(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    monkeypatch.delenv("JAMMAN_KEIN_UPDATE", raising=False)
    monkeypatch.delenv("CI", raising=False)
    gesehen = {}
    j.einstellung_schreiben("update_auto", "nein")
    # Nicht fest „3.145.230“: seit der Fassung 3.145.230 ist das nicht mehr
    # größer als die eigene Fassung, und fassung_melden bricht dann zu Recht ab.
    teile = j.eigene_fassung().split(".")
    teile[-1] = str(int(teile[-1]) + 1)
    neu = ".".join(teile)
    monkeypatch.setattr(j, "fassung_pruefen", lambda: neu)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        def pruefen():
            texte = []
            for w in alle(root):
                if getattr(w, "ist_knopf", False):
                    try:
                        texte.append(str(w.knopf_objekt.cget("text")))
                    except Exception:
                        pass
            if any(neu in t for t in texte):
                gesehen["knopf"] = next(t for t in texte if neu in t)
                root.quit()
            else:
                root.after(100, pruefen)

        root.after(100, pruefen)

    fahre(j, tk, monkeypatch, ablauf)
    assert neu in gesehen.get("knopf", "")


def test_selbsttest_starten_knopf_ruft_bericht(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    gesehen = {}
    monkeypatch.setattr(j, "frage_selbsttest", lambda *a, **k: ("einfach", False))

    def fake_ausfuehren(befehl, umgebung):
        gesehen["befehl"] = list(befehl)
        return "Selbsttestbericht OK"

    monkeypatch.setattr(j, "_selbsttest_ausfuehren", fake_ausfuehren)
    monkeypatch.setattr(j, "bericht_fenster",
                        lambda fenster, text: gesehen.__setitem__("bericht", text))
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        def suche():
            knoepfe = [w.knopf_objekt for w in alle(root)
                       if getattr(w, "ist_knopf", False)
                       and str(w.knopf_objekt.cget("text")).startswith("Selbsttest")]
            if knoepfe:
                knoepfe[0].invoke()
                root.after(100, warten)
                return
            root.after(100, suche)

        def warten():
            if gesehen.get("bericht"):
                root.quit()
            else:
                root.after(100, warten)

        root.after(100, suche)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("bericht") == "Selbsttestbericht OK"
    assert "--ohne-audio" in gesehen.get("befehl", [])


def test_selbsttest_nach_update_laeuft_einmal(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    tk = pytest.importorskip("tkinter")
    from tkinter import messagebox
    gesehen = {}
    monkeypatch.setattr(messagebox, "showinfo", lambda *a, **k: None)
    monkeypatch.setattr(messagebox, "showerror", lambda *a, **k: None)
    monkeypatch.setattr(messagebox, "showwarning", lambda *a, **k: None)

    j.einstellung_schreiben("selbsttest_nach_update", "ja")
    j.einstellung_schreiben("selbsttest_noetig", "1")
    monkeypatch.setattr(
        j, "_selbst_befehl",
        lambda *a: [sys.executable, "-c", "print('Selbsttest OK')"])
    monkeypatch.setattr(j, "bericht_fenster",
                        lambda fenster, text: gesehen.__setitem__("bericht", text))
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        def pruefen():
            if gesehen.get("bericht"):
                root.quit()
            else:
                root.after(100, pruefen)

        root.after(100, pruefen)

    fahre(j, tk, monkeypatch, ablauf)
    assert (gesehen.get("bericht") or "").strip() == "Selbsttest OK"


def test_mausrad_erreicht_den_entprellten_rueckruf(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    monkeypatch.setenv("JAMMAN_MAUSRAD", "1")
    tk = pytest.importorskip("tkinter")
    gesehen = {}

    def ablauf(root):
        root.jamman_zustand["rad_zaehler"] = 0

        def rad_senden():
            # Der Zeiger muss laut Handler ueber der Wellenflaeche stehen (die
            # groesste Canvas). Ohne Koordinaten traegt ein synthetisches
            # Ereignis x_root=-1 -> die Flaeche wuerde abweisen.
            canv = [w for w in alle(root) if w.winfo_class() == "Canvas"]
            flaeche = max(canv, key=lambda w: w.winfo_width())
            x = flaeche.winfo_rootx() + flaeche.winfo_width() // 2
            y = flaeche.winfo_rooty() + flaeche.winfo_height() // 2
            root.event_generate("<MouseWheel>", delta=120, rootx=x, rooty=y)

        def pruefen():
            zaehler = root.jamman_zustand.get("rad_zaehler", 0)
            if zaehler:
                gesehen["zaehler"] = zaehler
                root.after(200, root.quit)
            else:
                root.after(100, pruefen)

        root.after(100, rad_senden)
        root.after(200, pruefen)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("zaehler", 0) >= 1


def test_schmale_titelzeile_nimmt_den_status(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    monkeypatch.setattr(j, "waehle_skala", lambda *a, **k: 0.9)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    tk = pytest.importorskip("tkinter")
    gesehen = {}

    def ablauf(root):
        root.jamman_zustand["basis"] = str(karte)
        refs = root.jamman_regeln["knopf_refs"]
        root.jamman_knopf_zustand()
        refs["Neu einlesen"].invoke()

        def suche():
            listen = [w for w in alle(root) if w.winfo_class() == "Listbox"]
            if listen and max(x.size() for x in listen) >= 2:
                liste = max(listen, key=lambda x: x.size())
                liste.selection_set(0)
                liste.activate(0)
                liste.event_generate("<<ListboxSelect>>")
                root.jamman_knopf_zustand()
                root.after(100, anhoeren)
            else:
                root.after(100, suche)

        def anhoeren():
            refs["Anhören"].invoke()
            # 24.12.2026: Der Cursor-Takt ist jetzt 16 ms statt 300. Auf xvfb
            # gibt es keinen Ton; die Wiedergabe endet sofort und der Status
            # wird wieder geleert, bevor die frühere 200-ms-Prüfung sieht.
            # Der Titel wird synchron beim Klick gesetzt — das prüfen wir zuerst.
            if "spielt" in root.title():
                gesehen["titel"] = root.title()
                root.quit()
                return
            root.after(200, pruefen)

        def pruefen():
            titel = root.title()
            if "spielt" in titel:
                gesehen["titel"] = titel
                root.quit()
            else:
                root.after(100, pruefen)

        root.after(100, suche)

    fahre(j, tk, monkeypatch, ablauf)
    assert "spielt" in gesehen.get("titel", "")


def karte_und_patch(root, karte):
    """Kartenkopie setzen, Liste laden und den ersten Patch wählen."""
    root.jamman_zustand["basis"] = str(karte)
    refs = root.jamman_regeln["knopf_refs"]
    root.jamman_knopf_zustand()
    refs["Neu einlesen"].invoke()
    listen = [w for w in alle(root) if w.winfo_class() == "Listbox"]
    if not listen or max(x.size() for x in listen) < 2:
        return refs
    liste = max(listen, key=lambda x: x.size())
    liste.selection_set(0)
    liste.activate(0)
    liste.event_generate("<<ListboxSelect>>")
    root.jamman_knopf_zustand()
    return refs


def test_alle_angleichen_ruft_melde(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    monkeypatch.setattr(j, "frage_ja_nein", lambda *a, **k: True)
    gesehen = {}

    def fake_norm(basis, schreiben, fortschritt=None):
        gesehen["basis"] = basis
        if fortschritt is not None:
            fortschritt(0.5, "Normiert …")

    monkeypatch.setattr(j, "befehl_alle_normieren", fake_norm)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        gesehen["stand"] = refs["Alle Patches gleich laut machen …"].cget("state")
        refs["Alle Patches gleich laut machen …"].invoke()
        root.after(200, root.quit)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("basis") == str(karte)
    assert gesehen.get("stand") == "normal"


def test_tempo_aendern_schreibt_bpm(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    monkeypatch.setattr(j, "frage_tempo_aus_laenge", lambda *a, **k: (120.0, 4, 4))
    monkeypatch.setattr(j, "frage_ja_nein", lambda *a, **k: True)
    gesehen = {}

    def fake_aendern(*a, **k):
        gesehen["args"] = a
        gesehen["kwargs"] = k

    monkeypatch.setattr(j, "befehl_aendern", fake_aendern)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Tempo aus Länge"].invoke()

        def pruefe():
            if gesehen.get("args"):
                root.after(200, root.quit)
            else:
                root.after(100, pruefe)

        root.after(100, pruefe)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("args", ())[:2] == (str(karte), 1)
    assert gesehen.get("kwargs", {}).get("bpm") == 120.0


def test_einstellungen_anwenden_nutzt_ein_auswahlfeld(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    monkeypatch.setattr(j, "frage_ja_nein", lambda *a, **k: True)
    gesehen = {}

    def fake_aendern(*a, **k):
        gesehen["args"] = a
        gesehen["kwargs"] = k

    monkeypatch.setattr(j, "befehl_aendern", fake_aendern)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        auswahlen = [w.auswahl_objekt for w in alle(root)
                     if getattr(w, "ist_auswahl", False)]
        ziel = None
        for a in auswahlen:
            try:
                if a.variable.get() == "wie Vorlage":
                    ziel = a
                    break
            except Exception:
                pass
        assert ziel is not None
        wert = next(w for w in ziel.werte if w != "wie Vorlage")
        ziel._waehle(wert)
        refs["Änderungen am markierten Patch anwenden …"].invoke()

        def pruefe():
            if gesehen.get("args"):
                root.after(200, root.quit)
            else:
                root.after(100, pruefe)

        root.after(100, pruefe)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("args", ())[:2] == (str(karte), 1)


def test_tempo_uebernehmen_schreibt_bpm(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    monkeypatch.setattr(j, "frage_ja_nein", lambda *a, **k: True)
    gesehen = {}

    def fake_aendern(*a, **k):
        gesehen["args"] = a
        gesehen["kwargs"] = k

    monkeypatch.setattr(j, "befehl_aendern", fake_aendern)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Tempo übernehmen"].invoke()

        def pruefe():
            if gesehen.get("args"):
                root.after(200, root.quit)
            else:
                root.after(100, pruefe)

        root.after(100, pruefe)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("args", ())[:2] == (str(karte), 1)
    assert gesehen.get("kwargs", {}).get("bpm") is not None


def test_karte_auswerfen_bestaetigt_ohne_wirklich_auszuwerfen(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    monkeypatch.setattr(j, "frage_ja_nein", lambda *a, **k: True)
    gesehen = {}

    def fake_auswerfen(quelle, bestaetigen=None):
        gesehen["quelle"] = quelle
        gesehen["bestaetigt"] = bool(bestaetigen("Testvolume", True))

    monkeypatch.setattr(j, "befehl_auswerfen", fake_auswerfen)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Laufwerk auswerfen"].invoke()
        root.after(200, root.quit)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("quelle") == str(karte)
    assert gesehen.get("bestaetigt") is True


def test_sicherungen_verwalten_legt_sicherung_an(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    ziel = tmp_path / "sicherungen"
    j.einstellung_schreiben("sicherung_pfad", str(ziel))
    # Nur den Aufräum-Dialog ersetzen: er ruft sichern() sofort auf.
    monkeypatch.setattr(j, "fenster_aufraeumen",
                        lambda z, fenster, sichern=None: sichern() if sichern else None)
    tk = pytest.importorskip("tkinter")
    from tkinter import messagebox
    monkeypatch.setattr(messagebox, "showinfo", lambda *a, **k: None)
    monkeypatch.setattr(messagebox, "showerror", lambda *a, **k: None)
    monkeypatch.setattr(messagebox, "showwarning", lambda *a, **k: None)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        gesehen["stand"] = refs["Sicherungen verwalten"].cget("state")
        refs["Sicherungen verwalten"].invoke()

        def pruefe():
            try:
                inhalt = list(ziel.iterdir()) if ziel.is_dir() else []
            except OSError:
                inhalt = []
            if inhalt and time.time() - gesehen.get("t0", 0) > 2:
                root.quit()
            else:
                root.after(150, pruefe)

        gesehen["t0"] = time.time()
        root.after(150, pruefe)

    gesehen = {}
    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("stand") == "normal"
    assert ziel.is_dir() and any(ziel.iterdir())


def test_sicherung_zurueckholen_ruft_arbeit(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    j.einstellung_schreiben("sicherung_pfad", str(tmp_path))
    monkeypatch.setattr(j, "kartensicherungen",
                        lambda ziel: [(str(tmp_path / "sicherung"), time.time(), 2)])
    monkeypatch.setattr(j, "sicherung_titel", lambda pfad: [])
    monkeypatch.setattr(j, "sicherung_zeigen", lambda *a: True)
    gesehen = {}

    def fake_zurueck(*a, **k):
        gesehen["zurueck"] = a

    monkeypatch.setattr(j, "befehl_zuruecknehmen_alle", fake_zurueck)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Alte Fassung zurückholen"].invoke()

        def pruefe():
            if gesehen.get("zurueck"):
                root.after(200, root.quit)
            else:
                root.after(100, pruefe)

        root.after(100, pruefe)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("zurueck", ())[0] == str(karte)


def test_pedal_loeschen_anbieten_nutzt_den_usb_weg(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    monkeypatch.setattr(j, "frage_ja_nein", lambda *a, **k: "dritte")
    gesehen = {}
    tk = pytest.importorskip("tkinter")

    def fake_usb(*a, **k):
        j._USB_FENSTER.update({
            "wahl": tk.StringVar(value="sd"),
            "bereit": lambda: True,
            "ruhig": lambda: True,
            "loeschen": lambda: gesehen.__setitem__("geloescht", True),
            "anstossen": lambda: gesehen.__setitem__("angestossen", True),
        })

    monkeypatch.setattr(j, "usb_fenster", fake_usb)

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Löschen"].invoke()

        def pruefe():
            if gesehen.get("geloescht"):
                root.after(100, root.quit)
            else:
                root.after(100, pruefe)

        root.after(100, pruefe)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("geloescht") is True


def test_metronom_lautstaerke_setzt_den_wecker(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    tk = pytest.importorskip("tkinter")

    class _Spieler:
        @staticmethod
        def poll():
            return None

        @staticmethod
        def terminate():
            return None

        @staticmethod
        def wait(*a, **k):
            return 0

        @staticmethod
        def kill():
            return None

    gesehen = {}

    def ablauf(root):
        root.jamman_metronom["an"] = True
        root.jamman_metronom["gemischt"] = False
        root.jamman_zustand["spieler"] = _Spieler()
        root.jamman_zustand["t0"] = time.time()
        root.jamman_zustand["start"] = 0.0
        skalen = [w for w in alle(root) if w.winfo_class() == "Scale"]
        gesehen["skalen"] = len(skalen)
        if not skalen:
            root.quit()
            return
        skalen[0].set(55)

        def pruefe():
            if root.jamman_metronom.get("laut_wecker") is None:
                root.after(50, root.quit)
            else:
                root.after(100, pruefe)

        root.after(400, pruefe)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("skalen", 0) >= 1


def test_frage_lautstaerke_nennt_den_geltungsbereich():
    j = lade_werkzeug()
    tk = pytest.importorskip("tkinter")
    root = tk.Tk()
    root.withdraw()
    gesehen = {}

    def bedienen():
        dialog = [w for w in root.winfo_children()
                  if w.winfo_class() == "Toplevel"][-1]
        gesehen["titel"] = dialog.title()
        texte = []
        for w in alle(dialog):
            try:
                if "text" in w.keys():
                    texte.append(str(w.cget("text")))
            except Exception:
                pass
        gesehen["texte"] = texte
        knoepfe = [w.knopf_objekt for w in alle(dialog)
                   if getattr(w, "ist_knopf", False)]
        next(k for k in knoepfe
             if str(k.cget("text")) == "Diesen Patch ändern").invoke()

    try:
        root.after(200, bedienen)
        antwort = j.frage_lautstaerke(root, "Patch 13: zee quenzaa-f")
    finally:
        root.destroy()

    assert antwort == ("normal", None)
    assert gesehen.get("titel") == "Lautstärke ändern"
    text = "\n".join(gesehen.get("texte", []))
    assert "Nur dieser Patch wird geändert" in text
    assert "Auf gleichmäßige Lautstärke bringen" in text
    assert "Die lauteste Stelle wird auf -1 dB eingestellt." in text
    assert "Um … dB lauter oder leiser machen" in text


def test_lautstaerke_im_kontextmenue_und_hauptfenster(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    tk = pytest.importorskip("tkinter")
    gesehen = {}

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        menues = [w for w in alle(root) if w.winfo_class() == "Menu"]
        eintraege = []
        for m in menues:
            for i in range(m.index("end") + 1):
                try:
                    if m.type(i) != "separator":
                        eintraege.append(m.entrycget(i, "label"))
                except Exception:
                    pass
        gesehen["menue"] = "Lautstärke …" in eintraege
        gesehen["knopf"] = "Lautstärke …" in refs
        gesehen["einst"] = "Änderungen am markierten Patch anwenden …" in refs
        gesehen["alle"] = "Alle Patches gleich laut machen …" in refs
        root.quit()

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen == {"menue": True, "knopf": True, "einst": True, "alle": True}


def test_lautstaerke_normiert_nur_den_markierten_patch(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    monkeypatch.setattr(j, "frage_lautstaerke",
                        lambda *a, **k: ("normal", None))
    gesehen = {}

    def fake_aendern(*a, **k):
        gesehen["args"] = a
        gesehen["kwargs"] = k

    monkeypatch.setattr(j, "befehl_aendern", fake_aendern)
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        refs = karte_und_patch(root, karte)
        refs["Lautstärke …"].invoke()

        def pruefe():
            if gesehen.get("args"):
                root.after(200, root.quit)
            else:
                root.after(50, pruefe)

        root.after(100, pruefe)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("args", ())[:2] == (str(karte), 1)
    assert gesehen.get("kwargs", {}).get("normieren") is True
    assert gesehen.get("kwargs", {}).get("gain") is None


def test_teilen_nahtlos_startet_das_erste_teilstueck(tmp_path, monkeypatch):
    j = lade_werkzeug()
    grund(j, monkeypatch, tmp_path)
    karte = kleine_karte(j, tmp_path / "karte" / "JamManSoloXT")
    datei = tmp_path / "lang.wav"
    from test_schreibweg_2026_12_20 import ton_wav
    ton_wav(datei)
    monkeypatch.setattr(
        j, "teilen_fenster",
        lambda *a, **k: {"marken": [], "teile": 2, "pausen": False,
                         "schwelle": 35.0, "pause": 0.25, "fade": 0.0,
                         "nahtlos": True})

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
    gesehen = {}
    tk = pytest.importorskip("tkinter")

    def ablauf(root):
        karte_und_patch(root, karte)
        gesehen["ok"] = root.jamman_teilen_mit_datei(str(datei))
        zustand = root.jamman_zustand
        gesehen["nummern"] = list(zustand.get("nummern") or [])
        gesehen["spielend"] = zustand.get("spielend")
        gesehen["abschnitte"] = [a[0] for a in (zustand.get("abschnitte") or [])]
        root.after(200, root.quit)

    fahre(j, tk, monkeypatch, ablauf)
    assert gesehen.get("ok") is True
    neue = [n for n in gesehen.get("nummern", []) if n > 2]
    assert len(neue) == 2
    assert gesehen.get("spielend") == neue[0]
    assert gesehen.get("abschnitte", [None])[0] == neue[0]
    assert len(gesehen.get("abschnitte", [])) >= 2
