"""Regressionstests zu den Dialogen vom 19.12.2026.

- Der Fortschrittsdialog darf im Tk-Takt kein blockierendes `update()` aufrufen.
  Unter Tk 8.6 blieb dadurch „Sicherung anlegen“ bei „läuft seit 101 s“ stehen.
- Die Dateisuche muss Ordnernamen finden und die Ordnerliste filtern.
- Ohne Pausen-Schneiden dürfen „Schwelle“ und „Pause“ nicht mehr geprüft werden.

Die Dialogtests brauchen ein Tk. Ohne Bildschirm (z. B. Windows-Läufer ohne
Desktop) werden sie übersprungen; der Linux-Job läuft unter xvfb.
"""
from __future__ import annotations

import ast
import importlib.util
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
    assert "teilen_ueber_usb(quelle)" in abschnitt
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
            gesehen["treffer"] = dialog.jamman_datei_liste.get(0, "end")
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
    assert gesehen["treffer"] == ("Jamman-Sets 26/Sets 26/Nylon 2026 Benton Rhodes TD.wav",)
    assert ergebnis == ""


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
    assert "weggelassen" in gesehen["hinweis"].lower()
