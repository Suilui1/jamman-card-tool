#!/usr/bin/env python3
"""Prüft die Auslagerung des Sicherungsordners — auf jedem System.

Drei Wege, die überall gelten sollen:
  1. symbolische Verknüpfung  (macOS, Linux, Windows mit Entwicklermodus/Junction)
  2. Finder-Alias             (nur macOS)
  3. keine Auslagerung → der Pfad bleibt; Ziel fehlt → lokaler Ersatz (<pfad>-lokal)

Rückgabe 0 = alles wie erwartet, 1 = Befund. Aufruf: python3 tools/wurzel_pruefen.py
"""
import importlib.util
import os
import sys
import tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(os.path.dirname(HIER), ".jamman", "jamman.py")


def laden():
    spec = importlib.util.spec_from_file_location("jamman", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman"] = modul
    spec.loader.exec_module(modul)
    return modul


def main():
    j = laden()
    wurzel = tempfile.mkdtemp(prefix="wurzel-pruefung-")
    ziel = os.path.join(wurzel, "platte")
    os.makedirs(ziel)
    link = os.path.join(wurzel, "Sicherung")
    fehlt = os.path.join(wurzel, "Sicherung_fehlt")
    try:
        os.symlink(ziel, link)
        os.symlink(os.path.join(wurzel, "gibt-es-nicht"), fehlt)
    except OSError as fehler:
        print("  [Hinweis] Verknüpfung nicht möglich: %s" % fehler)
        return 0

    faelle = [("Verknüpfung", link, ziel),
              ("ohne Auslagerung", os.path.join(wurzel, "ohne"), os.path.join(wurzel, "ohne")),
              ("Ziel fehlt", fehlt, fehlt + "-lokal")]
    befunde = 0
    for name, pfad, soll in faelle:
        ist = j._sicherungswurzel(pfad)
        if os.path.realpath(ist) == os.path.realpath(soll):
            print("  [ok]   Sicherungsordner %s" % name)
        else:
            print("  [FEHL] Sicherungsordner %s: %s statt %s" % (name, ist, soll))
            befunde += 1

    if sys.platform == "darwin":
        echt = os.path.expanduser("~/JamMan-Sicherung Alias")
        if os.path.exists(echt):
            z = j._alias_macos(echt)
            if z and os.path.isdir(z):
                print("  [ok]   Finder-Alias aufgelöst")
            else:
                print("  [FEHL] Finder-Alias nicht aufgelöst")
                befunde += 1
        else:
            print("  [ok]   kein Finder-Alias vorhanden (übersprungen)")
    else:
        print("  [ok]   ohne Finder-Alias (%s)" % sys.platform)
    print("  Ergebnis: %s" % ("alles in Ordnung" if not befunde else "%d Befund(e)" % befunde))
    return 1 if befunde else 0


if __name__ == "__main__":
    sys.exit(main())
