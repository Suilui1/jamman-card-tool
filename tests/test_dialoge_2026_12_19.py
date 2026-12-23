"""Regressionstests zu den Dialogen vom 19.12.2026.

- Der Fortschrittsdialog darf im Tk-Takt kein blockierendes `update()` aufrufen.
  Unter Tk 8.6 blieb dadurch „Sicherung anlegen“ bei „läuft seit 101 s“ stehen.
- Die Dateisuche muss Ordnernamen finden und die Ordnerliste filtern.
- Ohne Pausen-Schneiden dürfen „Schwelle“ und „Pause“ nicht mehr geprüft werden.

Die Dialogtests brauchen ein Tk. Ohne Bildschirm (z. B. Windows-Läufer ohne
Desktop) werden sie übersprungen; der Linux-Job läuft unter xvfb.
"""
from __future__ import annotations

import array
import ast
import contextlib
import importlib.util
import io
import math
import sys
import wave
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_dialoge", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_dialoge"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


def tk_wurzel():
    tk = pytest.importorskip("tkinter")
    try:
        root = tk.Tk()
    except tk.TclError as fehler:
        pytest.skip("kein Tk-Bildschirm: %s" % fehler)
    root.withdraw()
    return tk, root


def test_fortschritt_ruft_kein_blockierendes_update_auf():
    """Tk 8.6 lief in f.update() endlos, weil der 100-ms-Takt sich neu plante."""
    baum = ast.parse(QUELLE.read_text(encoding="utf-8"))
    klasse = next(k for k in baum.body if isinstance(k, ast.ClassDef)
                  and k.name == "Fortschritt")
    blockierend = []
    for knoten in ast.walk(klasse):
        if (isinstance(knoten, ast.Call)
                and isinstance(knoten.func, ast.Attribute)
                and knoten.func.attr == "update"):
            blockierend.append(knoten.lineno)
    assert blockierend == [], "Fortschritt ruft update() wieder auf: %s" % blockierend
    assert "f.update_idletasks()" in QUELLE.read_text(encoding="utf-8")


def test_teilenvorschlag_ist_bei_ueber_20_minuten_drei():
    j = lade_werkzeug()
    assert j.teile_vorschlag(600) == 2
    assert j.teile_vorschlag(1200) == 2
    assert j.teile_vorschlag(1201) == 3
    assert j.teile_vorschlag(1292) == 3          # 21:32 aus Julius' Nylon-Datei
    assert j.teile_vorschlag(1801) == 4
    assert j.teile_vorschlag(2401) == 5
    assert j.teile_vorschlag(3070) == 6          # die 51:10-Datei ebenfalls


def test_freie_patch_nummern_fuellen_die_naechsten_luecken():
    j = lade_werkzeug()
    belegt = [("Patch01", "eins", ""), ("Patch03", "drei", "")]
    assert j.freie_patch_nummern(belegt, 3) == ["Patch02", "Patch04", "Patch05"]
    assert j.freie_patch_nummern(belegt, 0) == []
    assert j.freie_patch_nummern([("Patch%02d" % n, "", "") for n in range(1, 201)], 1) == []


def test_usb_weg_zeigt_das_teilen_angebot_statt_nur_hinweis():
    quelle = QUELLE.read_text(encoding="utf-8")
    abschnitt = quelle.split("    def audio_aufs_pedal", 1)[1].split(
        "        vorschlag = vorschlag_platz()", 1)[0]
    assert "Bitte im Hauptfenster kürzen" not in abschnitt
    assert "teilen_ueber_usb(quelle, zielformat(basis))" in abschnitt
    assert 'T("Teilen"), T("Auf 9:59 kürzen"), T("Abbrechen")' in abschnitt


def test_ordnersuche_filtert_und_findet_datei_im_unterordner(tmp_path):
    j = lade_werkzeug()
    tief = tmp_path / "Jamman-Sets 26" / "Sets 26"
    tief.mkdir(parents=True)
    (tief / "Nylon 2026 Benton Rhodes TD.wav").write_bytes(b"x")
    tk, root = tk_wurzel()
    gesehen = {}

    def phase1():
        dialoge = [w for w in root.winfo_children()
                   if w.winfo_class() == "Toplevel"]
        if not dialoge:
            root.after(50, phase1)
            return
        dialog = gesehen["dialog"] = dialoge[-1]
        dialog.jamman_such_feld.insert(0, "Jamman-Sets 26")
        gesehen["ordner"] = dialog.jamman_ordner_liste.get(0, "end")
        dialog.jamman_suche_starten()
        root.after(100, phase2)

    versuche = [0]

    def phase2():
        versuche[0] += 1
        dialog = gesehen["dialog"]
        if "beendet" in dialog.jamman_zustand_text.get() or versuche[0] > 100:
            gesehen["status"] = dialog.jamman_zustand_text.get()
            gesehen["treffer"] = dialog.jamman_datei_namen()
            gesehen["anzeige"] = dialog.jamman_datei_liste.get(0, "end")
            dialog.destroy()
            return
        root.after(50, phase2)

    try:
        root.after(50, phase1)
        ergebnis = j.datei_auswahl(root, "Suchtest", "*.wav", str(tmp_path))
    finally:
        root.destroy()
    assert gesehen["ordner"] == ("..", "Jamman-Sets 26/")
    assert gesehen["status"] == "Suche beendet: 1 Treffer"
    assert gesehen["treffer"] == ["Jamman-Sets 26/Sets 26/Nylon 2026 Benton Rhodes TD.wav"]
    assert gesehen["anzeige"][0].endswith("1 B")
    assert ergebnis == ""


def test_dateidialog_sortiert_und_filtert(tmp_path):
    import os

    j = lade_werkzeug()
    for name, groesse, zeit in (("a.wav", 5, 200), ("b.wav", 1, 300),
                                ("c.mp3", 10, 100), ("d.txt", 99, 400)):
        p = tmp_path / name
        p.write_bytes(b"x" * groesse)
        os.utime(p, (zeit, zeit))
    tk, root = tk_wurzel()
    gesehen = {}

    def phase1():
        dialog = [w for w in root.winfo_children()
                  if w.winfo_class() == "Toplevel"][-1]
        gesehen["dialog"] = dialog
        gesehen["name"] = dialog.jamman_datei_namen()

        def sortiere(label):
            dialog.jamman_sort_var.set(label)
            dialog.jamman_sortierung_anwenden()
            return dialog.jamman_datei_namen()

        gesehen["datum_auf"] = sortiere(j.T("Datum") + " ▲")
        gesehen["datum_ab"] = sortiere(j.T("Datum") + " ▼")
        gesehen["groesse_auf"] = sortiere(j.T("Größe") + " ▲")
        gesehen["groesse_ab"] = sortiere(j.T("Größe") + " ▼")
        dialog.jamman_format_var.set("MP3")
        dialog.jamman_format_anwenden()
        gesehen["format_mp3"] = dialog.jamman_datei_namen()
        gesehen["anzeige"] = dialog.jamman_datei_liste.get(0, "end")
        dialog.destroy()

    try:
        root.after(50, phase1)
        ergebnis = j.datei_auswahl(root, "Sortiertest", "*.wav *.mp3", str(tmp_path))
    finally:
        root.destroy()
    assert ergebnis == ""
    assert gesehen["name"] == ["a.wav", "b.wav", "c.mp3"]
    assert gesehen["datum_auf"] == ["c.mp3", "a.wav", "b.wav"]
    assert gesehen["datum_ab"] == ["b.wav", "a.wav", "c.mp3"]
    assert gesehen["groesse_auf"] == ["b.wav", "a.wav", "c.mp3"]
    assert gesehen["groesse_ab"] == ["c.mp3", "a.wav", "b.wav"]
    assert gesehen["format_mp3"] == ["c.mp3"]
    assert "10 B" in gesehen["anzeige"][0]


def test_dateidialog_formatfilter_gilt_auch_bei_der_suche(tmp_path):
    j = lade_werkzeug()
    ordner = tmp_path / "sets26"
    ordner.mkdir()
    (ordner / "zaeh.wav").write_bytes(b"x")
    (ordner / "zaeh.mp3").write_bytes(b"x")
    (tmp_path / "aussen.wav").write_bytes(b"x")
    tk, root = tk_wurzel()
    gesehen = {}
    versuche = [0]

    def phase2():
        versuche[0] += 1
        dialog = gesehen["dialog"]
        if "beendet" in dialog.jamman_zustand_text.get() or versuche[0] > 100:
            gesehen["namen"] = dialog.jamman_datei_namen()
            dialog.destroy()
            return
        root.after(50, phase2)

    def phase1():
        dialog = [w for w in root.winfo_children()
                  if w.winfo_class() == "Toplevel"][-1]
        gesehen["dialog"] = dialog
        dialog.jamman_format_var.set("WAV")
        dialog.jamman_format_anwenden()
        dialog.jamman_such_feld.insert(0, "sets26")
        dialog.jamman_suche_starten()
        root.after(100, phase2)

    try:
        root.after(50, phase1)
        ergebnis = j.datei_auswahl(root, "Formattest", "*.wav *.mp3", str(tmp_path))
    finally:
        root.destroy()
    assert ergebnis == ""
    assert gesehen["namen"] == ["sets26/zaeh.wav"]


def _schreibe_testwav(pfad):
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(44100)
        rahmen = bytearray()
        for i in range(44100):
            wert = int(1000 * math.sin(2 * math.pi * 440 * i / 44100))
            rahmen += wert.to_bytes(2, "little", signed=True) * 2
        w.writeframes(rahmen)


def test_pause_null_blockiert_nicht_wenn_pausen_aus(tmp_path):
    """„Pause s“=0 war auch bei ausgeschaltetem Häkchen ein Fehler; jetzt zählt es nicht."""
    j = lade_werkzeug()
    wav = tmp_path / "test.wav"
    _schreibe_testwav(wav)
    tk, root = tk_wurzel()
    gesehen = {}

    def phase1():
        dialoge = [w for w in root.winfo_children()
                   if w.winfo_class() == "Toplevel"]
        if not dialoge:
            root.after(50, phase1)
            return
        dialog = dialoge[-1]
        dialog.jamman_pausen_var.set(False)
        dialog.jamman_pausen_umschalten()
        gesehen["schwelle_aus"] = str(dialog.jamman_schwelle_feld.cget("state"))
        gesehen["pause_aus"] = str(dialog.jamman_pause_feld.cget("state"))
        gesehen["hinweis"] = dialog.jamman_hilfe_var.get()
        dialog.jamman_pause_var.set("0")
        dialog.jamman_fertig()
        gesehen["zerstoert"] = not bool(dialog.winfo_exists())

    try:
        root.after(150, phase1)
        wert = j.teilen_fenster(str(wav), root, teile=3, an_pausen=False)
    finally:
        root.destroy()
    assert gesehen["schwelle_aus"] == "disabled"
    assert gesehen["pause_aus"] == "disabled"
    assert "gleichmäßig" in gesehen["hinweis"].lower()
    assert gesehen["zerstoert"]
    assert wert is not None
    assert wert["teile"] == 3
    assert wert["pausen"] is False
    assert wert["marken"] == []


def test_pausen_hinweis_erklaert_schwelle_pause_und_naht(tmp_path):
    j = lade_werkzeug()
    wav = tmp_path / "test.wav"
    _schreibe_testwav(wav)
    tk, root = tk_wurzel()
    gesehen = {}

    def phase1():
        dialoge = [w for w in root.winfo_children()
                   if w.winfo_class() == "Toplevel"]
        if not dialoge:
            root.after(50, phase1)
            return
        dialog = dialoge[-1]
        gesehen["hinweis"] = dialog.jamman_hilfe_var.get()
        gesehen["schwelle"] = str(dialog.jamman_schwelle_feld.cget("state"))
        gesehen["pause"] = str(dialog.jamman_pause_feld.cget("state"))
        dialog.destroy()

    try:
        root.after(150, phase1)
        wert = j.teilen_fenster(str(wav), root, teile=3, an_pausen=True)
    finally:
        root.destroy()
    assert wert is None
    assert gesehen["schwelle"] == "normal"
    assert gesehen["pause"] == "normal"
    assert "Schwelle %" in gesehen["hinweis"]
    assert "Pause s" in gesehen["hinweis"]
    assert "bleibt erhalten" in gesehen["hinweis"].lower()
    assert "weggelassen" not in gesehen["hinweis"].lower()


def _schreibe_pausenwav(pfad):
    """3 s Ton, 0,8 s Pause, 3 s Ton, 0,8 s Pause, 3 s Ton."""
    rate = 44100

    def ton(sekunden):
        return array.array(
            "h",
            (int(1000 * math.sin(2 * math.pi * 440 * i / rate))
             for i in range(int(rate * sekunden))),
        )

    stille = array.array("h", [0]) * int(rate * 0.8)
    daten = ton(3) + stille + ton(3) + stille + ton(3)
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(daten.tobytes())
    return daten.tobytes()


def test_teilen_erhaelt_die_pausen_und_ergibt_samplegenau_das_original(
        tmp_path, monkeypatch):
    """Die frühere Vorgabe entfernte die Pause: 10,6 s wurden zu 3 × 3,0 s."""
    j = lade_werkzeug()
    wav = tmp_path / "pausen.wav"
    original = _schreibe_pausenwav(wav)
    bereiche = []
    schneiden = j.schneide_bereich

    def merke_schneiden(quelle, ziel, von, bis, fade_ms=0.0):
        bereiche.append((von, bis))
        return True

    monkeypatch.setattr(j, "schneide_bereich", merke_schneiden)
    monkeypatch.setattr(j, "befehl_aufspielen", lambda *a, **k: None)
    with contextlib.redirect_stdout(io.StringIO()):
        j.befehl_teilen(str(tmp_path / "basis"), str(wav), "Pausenprobe", True,
                        teile=3, sinnvoll=True, schwelle=0.35, min_pause=0.25,
                        fade_naht=0.0)

    assert len(bereiche) == 3
    assert bereiche[0][0] == 0.0
    assert bereiche[-1][1] == pytest.approx(10.6)
    assert [round(b, 2) for _, b in bereiche[:-1]] == [3.8, 7.6]
    for links, rechts in zip(bereiche, bereiche[1:]):
        assert links[1] == pytest.approx(rechts[0])
    assert sum((b - a) for a, b in bereiche) * 44100 == pytest.approx(467460, abs=1)

    zusammen = b""
    for nummer, (von, bis) in enumerate(bereiche, 1):
        ziel = tmp_path / ("teil%d.wav" % nummer)
        assert schneiden(str(wav), str(ziel), von, bis, 0.0)
        with wave.open(str(ziel), "rb") as w:
            zusammen += w.readframes(w.getnframes())
    assert zusammen == original


def test_usb_loeschen_im_schreiben_menu_und_im_rechtsklick(monkeypatch):
    """Löschen steht direkt unter Schreiben und im Rechtsklick der Patchliste."""
    import time

    j = lade_werkzeug()
    tk, root = tk_wurzel()
    fehler = []
    root.report_callback_exception = (
        lambda *a: fehler.append("".join(__import__("traceback").format_exception(*a)))
    )
    monkeypatch.setattr(j, "_greenglass", lambda: None)
    monkeypatch.setattr(j, "_geraet_holen", lambda *a, **k: None)
    monkeypatch.setattr(j, "_geraet_schliessen", lambda *a, **k: None)

    def widgets(w):
        yield w
        for kind in w.winfo_children():
            yield from widgets(kind)

    fenster = None
    try:
        j.usb_fenster(root)
        root.update()
        fenster = j._USB_FENSTER.get("fenster")
        assert fenster is not None
        for _ in range(200):
            root.update()
            if not j._USB_FENSTER.get("laeuft"):
                break
            time.sleep(0.01)
        alle = list(widgets(fenster))
        schreiben = next(
            w for w in alle
            if w.winfo_class() == "TMenubutton"
            and str(w.cget("text")).startswith(j.T("Schreiben"))
        )
        menue = fenster.nametowidget(schreiben["menu"])
        oben = [menue.entrycget(i, "label")
                for i in range(menue.index("end") + 1)]
        assert j.T("Platz löschen …") in oben
        for i in range(menue.index("end") + 1):
            if menue.type(i) == "cascade":
                unten = fenster.nametowidget(menue.entrycget(i, "menu"))
                untere = [unten.entrycget(k, "label")
                          for k in range(unten.index("end") + 1)]
                assert j.T("Platz löschen …") not in untere
        rechtsklick = [
            w for w in alle if w.winfo_class() == "Menu"
            and j.T("Ganze Kopie ins Hauptfenster holen …") in [
                w.entrycget(i, "label")
                for i in range(w.index("end") + 1)
                if w.type(i) != "separator"
            ]
        ]
        assert len(rechtsklick) == 1
        assert j.T("Platz löschen …") in [
            rechtsklick[0].entrycget(i, "label")
            for i in range(rechtsklick[0].index("end") + 1)
        ]
        assert not fehler
    finally:
        j._USB_FENSTER["stop"] = None
        j._USB_FENSTER["fenster"] = None
        j._USB_FENSTER["laeuft"] = False
        if fenster is not None:
            try:
                fenster.destroy()
            except Exception:
                pass
        root.destroy()


def test_teilen_dialog_zeigt_nahtlos_hinweis_und_gibt_wahl_zurueck(tmp_path):
    """Nahtlos-Hinweis nennt Werkzeug und Pedal; das Häkchen kommt zurück."""
    j = lade_werkzeug()
    wav = tmp_path / "test.wav"
    _schreibe_testwav(wav)
    tk, root = tk_wurzel()
    gesehen = {}

    def alle_kinder(w):
        for kind in w.winfo_children():
            yield kind
            yield from alle_kinder(kind)

    def phase1():
        dialoge = [w for w in root.winfo_children()
                   if w.winfo_class() == "Toplevel"]
        if not dialoge:
            root.after(50, phase1)
            return
        dialog = dialoge[-1]
        texte = []
        for w in alle_kinder(dialog):
            try:
                if "text" in w.keys():
                    texte.append(str(w.cget("text")))
            except Exception:
                pass
        gesehen["text"] = "\n".join(texte)
        gesehen["moeglich"] = dialog.jamman_nahtlos_moeglich
        dialog.jamman_nahtlos_var.set(True)
        dialog.jamman_fertig()

    try:
        root.after(150, phase1)
        wert = j.teilen_fenster(str(wav), root, teile=3, an_pausen=False)
    finally:
        root.destroy()

    assert wert is not None
    assert wert["nahtlos"] is True
    assert gesehen.get("moeglich") is True
    assert "Nahtlos abspielen" in gesehen.get("text", "")
    assert "FS3X" in gesehen.get("text", "")
    assert "2 Sekunden" in gesehen.get("text", "")
    assert "automatisch weiter" in gesehen.get("text", "")
