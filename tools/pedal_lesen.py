#!/usr/bin/env python3
"""Liest NUR vom Pedal: Kennung, Eigenschaften, oberste Ordner. Schreibt nichts.

Aufruf:  python3 tools/pedal_lesen.py         (sucht den Anschluß selbst)
Rückgabe: 0 = gelesen, 1 = kein Pedal gefunden. 3.12.2026.
"""
import importlib.util
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(os.path.dirname(HIER), ".jamman", "greenglass.py")


def main():
    spec = importlib.util.spec_from_file_location("greenglass", QUELLE)
    gg = importlib.util.module_from_spec(spec)
    sys.modules["greenglass"] = gg
    spec.loader.exec_module(gg)
    # ALLE Anschlüsse probieren (3.12.2026): Auf dem Mac lagen zwei Einträge vor — ein
    # Alt-Eintrag und das Pedal. Wer nur den ersten nimmt, meldet fälschlich »keine
    # Antwort« und schließt dann auf ein Geräteproblem. Das Werkzeug selbst probiert
    # ebenfalls alle Anschlüsse.
    anschluesse = gg.finde_anschluesse()
    print("  Anschlüsse:    %s" % (", ".join(anschluesse) or "keine"))
    geraet, fehler_liste = None, []
    for pfad in anschluesse:
        try:
            geraet = gg.JamManUSB(pfad)
            break
        except Exception as fehler:
            fehler_liste.append("%s: %s" % (pfad, fehler))
    if geraet is None:
        try:
            geraet = gg.JamManUSB()
        except Exception as fehler:
            print("  kein Pedal gefunden: %s: %s" % (type(fehler).__name__, fehler))
            for zeile in fehler_liste:
                print("    %s" % zeile)
            return 1
    try:
        print("  Anschluß:      %s" % geraet.geraet)
        print("  Kennung:       %s" % (geraet.kopf or {}))
        try:
            print("  Eigenschaften: %s" % (geraet.eigenschaften() or {}))
        except Exception as fehler:
            print("  Eigenschaften: nicht lesbar (%s)" % fehler)
        for pfad in ("/",):
            try:
                dateien, ordner = geraet.ordner(pfad)
                print("  %s: %d Ordner, %d Dateien" % (pfad, len(ordner), len(dateien)))
                for name in list(ordner)[:6]:
                    print("    Ordner: %s" % name)
            except Exception as fehler:
                print("  %s: nicht lesbar (%s)" % (pfad, fehler))
        return 0
    finally:
        try:
            geraet.close()
        except Exception:
            pass


if __name__ == "__main__":
    sys.exit(main())
