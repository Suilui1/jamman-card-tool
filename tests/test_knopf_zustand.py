#!/usr/bin/env python3
"""Prüft: »Datei aufs Pedal« ohne Karte gesperrt, mit Karte frei.

Anlaß 7.12.2026 (Julius: »was ist mit dem knopf datei aufs pedal, wann greift die«):
Der Knopf wurde ohne Karte gesperrt und blieb gesperrt, auch als die Karte gewählt
war. Der bisherige Funktionstest startete immer MIT Karte und sah das nie.
"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", ".jamman"))

import jamman  # noqa: E402

DEMO = "/tmp/demo-karte/JamManSoloXT"
fehler = []


def main():
    import tkinter
    echt = tkinter.Tk.mainloop
    merker = {}

    def fake_mainloop(self, *a, **k):
        self.update()
        merker["w"] = self
        zustand = getattr(self, "jamman_zustand", None)
        knopf = None

        def suche(w):
            nonlocal knopf
            for kind in w.winfo_children():
                ziel = getattr(kind, "knopf_objekt", kind)
                try:
                    txt = str(ziel.cget("text"))
                except Exception:
                    txt = ""
                if not txt:
                    txt = getattr(ziel, "_text", "") or ""
                if txt == jamman.T("Datei aufs Pedal"):
                    knopf = ziel
                suche(kind)

        suche(self)
        if knopf is None:
            fehler.append("Knopf »Datei aufs Pedal« nicht gefunden")
            self.destroy()
            return
        if str(knopf.cget("state")) != "disabled":
            fehler.append("ohne Karte NICHT gesperrt (Zustand: %s)"
                          % knopf.cget("state"))
        try:
            if not os.path.isdir(DEMO):
                jamman.subprocess.run([sys.executable,
                                       os.path.join(HIER, "..", "..", "werkzeuge",
                                                    "demo_karte.py"), DEMO],
                                      check=True)
            basis = jamman.karte_pruefen(DEMO)
            zustand["basis"] = basis
            self.jamman_knopf_zustand()
        except Exception as ausnahme:
            fehler.append("Karte setzen: %s" % ausnahme)
        if str(knopf.cget("state")) != "normal":
            fehler.append("mit Karte WEITER gesperrt (Zustand: %s)"
                          % knopf.cget("state"))
        self.destroy()

    tkinter.Tk.mainloop = fake_mainloop
    try:
        jamman.gui(None)
    finally:
        tkinter.Tk.mainloop = echt

    if fehler:
        print("  [FEHL] " + "\n  [FEHL] ".join(fehler))
        return 1
    print("  [ok]   ohne Karte gesperrt, mit Karte frei")
    return 0


if __name__ == "__main__":
    sys.exit(main())
