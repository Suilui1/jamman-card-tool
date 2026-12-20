"""Smoke-Test für das USB-Fenster (20.12.2026).

Anlaß: `_usb_fenster_bauen` war die zweitgrößte Lücke der Coverage-Messung
(1587 von 1943 Anweisungen nie ausgeführt). Das Fenster lässt sich ohne
Gerät bauen: der Aufbau ruft das USB-Modul nicht. Geprüft wird, daß es
entsteht, die erwarteten Aktionen anbietet und ein zweiter Aufruf dasselbe
Fenster holt statt ein zweites zu öffnen.
"""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_usbfenster_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_usbfenster_test"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


def tk_wurzel():
    tk = pytest.importorskip("tkinter")
    root = None
    try:
        root = tk.Tk()
    except tk.TclError as fehler:
        pytest.skip("kein Tk-Bildschirm: %s" % fehler)
    if root is None:              # pytest.skip wirft; das weiß CodeQL nicht
        pytest.skip("kein Tk-Bildschirm")
    root.withdraw()
    return tk, root


def test_usb_fenster_baut_ohne_geraet_und_bleibt_ein_fenster():
    j = lade_werkzeug()
    _tk, root = tk_wurzel()
    vorher = dict(j._USB_FENSTER)
    f = None
    try:
        # Direkt bauen, ohne den USB-Faden zu starten: der ginge sonst am
        # echten Pedal an den seriellen Anschluss und hielte ihn fuer den
        # naechsten Test besetzt (20.12.2026, im Gesamtlauf gesehen).
        j._usb_fenster_bauen(root, object())
        f = j._USB_FENSTER.get("fenster")
        assert f is not None
        assert f.title() == j.T("Pedal über USB")
        assert callable(getattr(f, "jamman_audio_starten", None))
        assert callable(getattr(f, "jamman_holen_starten", None))
        assert len(f.winfo_children()) >= 5

        anzahl = len([w for w in root.winfo_children()
                      if w.winfo_class() == "Toplevel"])
        j.usb_fenster(root)
        anzahl_danach = len([w for w in root.winfo_children()
                             if w.winfo_class() == "Toplevel"])
        assert anzahl_danach == anzahl
        assert j._USB_FENSTER.get("fenster") is f

        # Der Bau startet den Anschluss-Thread. Ihn zu Ende laufen lassen und
        # den Port freigeben, sonst ist er fuer den naechsten Test belegt.
        ende = time.time() + 20
        while time.time() < ende and j._USB_FENSTER.get("laeuft"):
            root.update()
            time.sleep(0.05)
        j._geraet_schliessen()
    finally:
        try:
            if f is not None and f.winfo_exists():
                f.destroy()
        except Exception:
            # Fenster kann nach einem Fehlschlag schon zerstört sein.
            pass
        j._USB_FENSTER.clear()
        j._USB_FENSTER.update(vorher)
        root.destroy()


def test_finder_ziel_nur_fuer_gewaehlten_speicher(tmp_path):
    j = lade_werkzeug()
    ordner = tmp_path / "intern"
    ordner.mkdir()
    stand = {"geholt": str(ordner), "geholt_speicher": "intern"}
    assert j._finder_ziel(stand, "intern") == str(ordner)
    assert j._finder_ziel(stand, "sd") is None
    assert j._finder_ziel({}, "intern") is None
    ordner.rmdir()
    assert j._finder_ziel(stand, "intern") is None


def test_finder_eintrag_und_knopf_erst_nach_passender_kopie_aktiv(tmp_path):
    j = lade_werkzeug()
    tk, root = tk_wurzel()
    vorher = dict(j._USB_FENSTER)
    f = None
    try:
        j._usb_fenster_bauen(root, object())
        f = j._USB_FENSTER.get("fenster")
        root.update_idletasks()

        def alle(widget):
            kinder = []
            for kind in widget.winfo_children():
                kinder.append(kind)
                kinder.extend(alle(kind))
            return kinder

        menu = next(m for m in alle(f) if isinstance(m, tk.Menu) and any(
            str(m.entrycget(i, "label")) == "Im Finder zeigen"
            for i in range(m.index("end") + 1)))
        eintrag = next(i for i in range(menu.index("end") + 1)
                       if str(menu.entrycget(i, "label")) == "Im Finder zeigen")
        knopf = next(w.knopf_objekt for w in alle(f)
                     if getattr(w, "knopf_objekt", None) is not None
                     and w.knopf_objekt.cget("text") == "Im Finder zeigen")

        assert menu.entrycget(eintrag, "state") == "disabled"
        assert knopf.cget("state") == "disabled"

        kopie = tmp_path / "intern"
        kopie.mkdir()
        j._USB_FENSTER["finder_merken"](str(kopie), "intern")
        assert menu.entrycget(eintrag, "state") == "normal"
        assert knopf.cget("state") == "normal"

        j._USB_FENSTER["wahl"].set("sd")
        j._USB_FENSTER["finder_zustand"]()
        assert menu.entrycget(eintrag, "state") == "disabled"
        assert knopf.cget("state") == "disabled"
        j._USB_FENSTER["wahl"].set("intern")
        j._USB_FENSTER["finder_zustand"]()
        assert menu.entrycget(eintrag, "state") == "normal"
        assert knopf.cget("state") == "normal"

        kopie.rmdir()
        j._USB_FENSTER["finder_zustand"]()
        assert menu.entrycget(eintrag, "state") == "disabled"
        assert knopf.cget("state") == "disabled"

        ende = time.time() + 20
        while time.time() < ende and j._USB_FENSTER.get("laeuft"):
            root.update()
            time.sleep(0.05)
        j._geraet_schliessen()
    finally:
        try:
            if f is not None and f.winfo_exists():
                f.destroy()
        except Exception:
            pass
        j._USB_FENSTER.clear()
        j._USB_FENSTER.update(vorher)
        root.destroy()
