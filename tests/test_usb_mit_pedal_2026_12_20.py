"""USB-Fenster mit angeschlossenem Pedal (20.12.2026).

Läuft nur, wenn ein JamMan am seriellen Anschluss erreichbar ist; ohne
Gerät (CI) wird der Test übersprungen. Geprüft wird der LESEWEG: das
USB-Fenster verbindet sich, liest den internen Speicher und zeigt die
Patch-Liste. Es wird nichts geschrieben, gelöscht oder umbenannt.
"""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location("jamman_usbpedal_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_usbpedal_test"] = modul
    spec.loader.exec_module(modul)
    sys.path.insert(0, str(QUELLE.parent))
    modul.sprache_setzen("de")
    return modul


def alle(w):
    for kind in w.winfo_children():
        yield kind
        yield from alle(kind)


def test_usb_fenster_liest_den_internen_speicher():
    j = lade_werkzeug()
    greenglass = None
    try:
        import greenglass
    except Exception as fehler:
        pytest.skip("greenglass fehlt: %s" % fehler)
    if greenglass is None:          # pytest.skip wirft; das weiß CodeQL nicht
        pytest.skip("greenglass fehlt")
    try:
        anschluesse = greenglass.finde_anschluesse()
    except Exception:
        anschluesse = []
    if not anschluesse:
        pytest.skip("kein Pedal am seriellen Anschluss")
    # 24.12.2026: Ein Port kann da sein, obwohl das Pedal aus/umgesteckt ist.
    # Dann antwortet es nicht; der Test hat nichts zu prüfen und überspringt.
    try:
        _probe = greenglass.JamManUSB(anschluesse[0])
        _probe.close()
    except Exception as _fehler:
        pytest.skip("Pedal antwortet nicht: %s" % str(_fehler)[:120])

    tk = pytest.importorskip("tkinter")
    from tkinter import messagebox

    gemeldet = []
    monkeypatch = pytest.MonkeyPatch()
    monkeypatch.setattr(messagebox, "showinfo", lambda *a, **k: gemeldet.append(a))
    monkeypatch.setattr(messagebox, "showerror", lambda *a, **k: gemeldet.append(a))
    monkeypatch.setattr(messagebox, "showwarning", lambda *a, **k: gemeldet.append(a))
    monkeypatch.setattr(messagebox, "askyesno", lambda *a, **k: False)

    root = tk.Tk()
    root.withdraw()
    fehler = []
    root.report_callback_exception = (
        lambda *a: fehler.append("".join(__import__("traceback").format_exception(*a))))
    fenster = None
    try:
        j.usb_fenster(root)
        fenster = j._USB_FENSTER.get("fenster")
        liste = None
        ende = time.time() + 30
        while time.time() < ende:
            root.update()
            time.sleep(0.05)
            listen = [w for w in alle(fenster) if w.winfo_class() == "Listbox"]
            if listen and max(x.size() for x in listen) > 0:
                liste = max(listen, key=lambda x: x.size())
                break
        assert liste is not None, "USB-Fenster blieb ohne Patchliste; Meldungen=%r Fehler=%r" % (gemeldet[:3], fehler[:1])
        assert liste.size() > 0
        assert liste.get(0).startswith("Patch")
        assert not fehler
    finally:
        try:
            if fenster is not None:
                fenster.destroy()
        except Exception:
            # Fenster kann nach einem Fehlschlag schon zu sein.
            pass
        try:
            j._geraet_schliessen()
        except Exception:
            # Anschluss war schon geschlossen.
            pass
        root.destroy()
        monkeypatch.undo()
