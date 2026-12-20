#!/usr/bin/env python3
"""Regel pro Knopf: jeder Knopf wird gegen seine Zustandsregel geprüft.

Anlaß 7.12.2026 (Julius: »was ist mit dem knopf datei aufs pedal, wann greift die«
und »ja regel pro knopf«): Der bisherige Funktionstest drückte Knöpfe, ohne ihren
Zustand zu prüfen, und startete immer MIT Karte. »Datei aufs Pedal« war bei Karte
gesperrt und kein Test sah es.

Regeln (aus gui(): braucht_karte, braucht_auswahl, schreibend):
  · braucht_karte   → ohne Karte gesperrt, mit Karte frei
  · braucht_auswahl → mit Karte ohne Auswahl gesperrt, mit Auswahl frei
  · schreibend      → bei Nur-Lesen gesperrt
"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", ".jamman"))

import jamman  # noqa: E402

DEMO = "/tmp/demo-karte/JamManSoloXT"
fehler = []


def zustand_von(refs, name):
    k = refs.get(name)
    if k is None:
        return None
    try:
        return str(k.cget("state"))
    except Exception:
        return "?"


def main():
    import tkinter
    echt = tkinter.Tk.mainloop

    def fake_mainloop(self, *a, **k):
        self.update()
        regeln = getattr(self, "jamman_regeln", None)
        if not regeln:
            fehler.append("Regeln (jamman_regeln) fehlen")
            self.destroy()
            return
        refs = regeln["knopf_refs"]
        karte = regeln["braucht_karte"]
        auswahl = regeln["braucht_auswahl"]
        schreibend = regeln["schreibend"]

        # 1) OHNE KARTE: jeder kartenabhängige Knopf gesperrt
        for name in karte:
            z = zustand_von(refs, name)
            if z is None:
                fehler.append("%s fehlt in knopf_refs" % name)
            elif z != "disabled":
                fehler.append("ohne Karte: %s ist %s (soll disabled)" % (name, z))
        # Ohne Karte gibt es keine Auswahl: auch diese Gruppe muß zu sein.
        # Anlaß 20.12.2026: 12 von 14 waren ohne Karte fälschlich normal.
        for name in auswahl:
            z = zustand_von(refs, name)
            if z is None:
                fehler.append("%s fehlt in knopf_refs" % name)
            elif z != "disabled":
                fehler.append("ohne Karte: %s ist %s (soll disabled, Auswahl)" % (name, z))

        # 1b) OHNE KARTE muß »Datei aufs Pedal« bedienbar sein — es schreibt
        # dann über USB (8.12.2026, Julius: »datei aufs pedal muss die gleiche
        # funktion haben wie audio aufs pedal im usb fenster«).
        z = zustand_von(refs, "Datei aufs Pedal")
        if z is None:
            fehler.append("Datei aufs Pedal fehlt in knopf_refs")
        elif z != "normal":
            fehler.append("ohne Karte: Datei aufs Pedal ist %s (soll normal)" % z)

        # 2) MIT KARTE, OHNE AUSWAHL
        try:
            if not os.path.isdir(DEMO):
                jamman.subprocess.run(
                    [sys.executable, os.path.join(HIER, "..", "..", "werkzeuge",
                                                  "demo_karte.py"), DEMO], check=True)
            basis = jamman.karte_pruefen(DEMO)
            zust = self.jamman_zustand
            zust["basis"] = basis
            # Listbox leeren, damit sicher keine Auswahl steht
            listen = []

            def sammle(w):
                for kind in w.winfo_children():
                    if kind.winfo_class() == "Listbox":
                        listen.append(kind)
                    sammle(kind)

            sammle(self)
            for li in listen:
                try:
                    li.selection_clear(0, "end")
                except Exception:
                    pass
            self.jamman_knopf_zustand()
        except Exception as ausnahme:
            fehler.append("Karte setzen: %s" % ausnahme)
            self.destroy()
            return

        for name in karte:
            z = zustand_von(refs, name)
            if z != "normal":
                # Anhören/Stopp sind zugleich auswahlabhängig — dort ist disabled richtig.
                if name in auswahl:
                    continue
                fehler.append("mit Karte: %s ist %s (soll normal)" % (name, z))
        for name in auswahl:
            z = zustand_von(refs, name)
            if z != "disabled":
                fehler.append("ohne Auswahl: %s ist %s (soll disabled)" % (name, z))

        # 3) MIT AUSWAHL: die auswahlabhängigen Knöpfe frei
        for li in listen:
            try:
                if li.size():
                    li.selection_set(0)
            except Exception:
                pass
        self.jamman_knopf_zustand()
        for name in auswahl:
            z = zustand_von(refs, name)
            if name in ("Anhören", "Stopp"):
                continue
            if z != "normal":
                fehler.append("mit Auswahl: %s ist %s (soll normal)" % (name, z))

        # 4) NUR-LESEN: die schreibenden Knöpfe gesperrt
        jamman.NUR_LESEN = True
        try:
            self.jamman_knopf_zustand()
        finally:
            pass
        for name in schreibend:
            z = zustand_von(refs, name)
            if z != "disabled":
                fehler.append("Nur-Lesen: %s ist %s (soll disabled)" % (name, z))
        jamman.NUR_LESEN = False

        # Karte nach einer Auswahl verloren: die Auswahl ist auch weg.
        zust["basis"] = None
        self.jamman_knopf_zustand()
        for name in auswahl:
            z = zustand_von(refs, name)
            if z != "disabled":
                fehler.append("Kartenverlust: %s ist %s (soll disabled)" % (name, z))

        self.destroy()

    # 13.12.2026: »OHNE KARTE« muß auch ohne Karte gelten. Sonst findet das Werkzeug
    # die ECHTE Karte des Nutzers, sobald eine eingebunden ist — dann sind die
    # kartenabhängigen Knöpfe mit Recht frei, und der Test meldet sieben Fehler, die
    # keine sind (an Julius' Mac mit eingelegter Karte gemessen: Card: /Volumes/JAMMAN).
    # Ein Rechner ohne Karte liefert hier keine Kandidaten; genau das wird nachgestellt.
    jamman.karten_kandidaten = lambda: []
    tkinter.Tk.mainloop = fake_mainloop
    try:
        jamman.gui(None)
    finally:
        tkinter.Tk.mainloop = echt

    if fehler:
        for f in fehler:
            print("  [FEHL] " + f)
        return 1
    print("  [ok]   Regel pro Knopf: %d Regeln geprüft" % 3)
    return 0


if __name__ == "__main__":
    sys.exit(main())
