#!/usr/bin/env python3
"""Zielt das Aktualisieren auf das LAUFENDE Bündel? (9.12.2026)

Anlaß: `_laufende_app()` las `sys.executable` — also den Python-Interpreter.
Mit Homebrew-Python ist das kein `.app` (None), mit dem Framework ist es
`…/Python.app`. Das Update zielte dann in den Rückfallweg `~/Applications`,
und es lagen zwei Fassungen nebeneinander: .170 in `~/Applications`, .172 in
`/Applications`. Hier wird die reine Ableitung geprüft, ohne Bündel und ohne
Karte.

Aufruf als Skript:  python3 tests/test_app_pfad.py
Oder über pytest:    python -m pytest tests/test_app_pfad.py -q
"""
import inspect
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", ".jamman"))

import jamman as j

BUENDEL_SKRIPT = ("/x/JamMan Card Tool.app/Contents/Resources/programm/"
                  ".jamman/jamman.py")
PROJEKT_SKRIPT = "/x/jamman-card-tool/.jamman/jamman.py"


def befunde():
    """Alle Abweichungen als Liste — leer heißt in Ordnung."""
    fehler = []

    erkannt = j.app_pfad(BUENDEL_SKRIPT)
    if erkannt != "/x/JamMan Card Tool.app":
        fehler.append("Bündelpfad nicht erkannt: %r" % (erkannt,))

    if j.app_pfad(PROJEKT_SKRIPT) is not None:
        fehler.append("Projektordner fälschlich als Bündel erkannt")

    # Der Docstring nennt sys.executable als abschreckendes Beispiel — zählt nicht.
    quelle = re.sub(r'"""[\s\S]*?"""', "", inspect.getsource(j._laufende_app))
    if "sys.executable" in quelle:
        fehler.append("_laufende_app liest noch sys.executable (Interpreter statt Bündel)")
    if "app_pfad(__file__)" not in quelle:
        fehler.append("_laufende_app leitet nicht aus dem Skriptpfad ab")
    return fehler


def test_app_pfad_ist_das_laufende_buendel():
    """pytest-Einstieg: keine Abweichung."""
    assert befunde() == []


if __name__ == "__main__":
    fehler = befunde()
    for f in fehler:
        print("  [FEHL] " + f)
    print("  %s" % ("[ok]   Ziel ist das laufende Bündel" if not fehler
                    else "%d Befund(e)" % len(fehler)))
    sys.exit(1 if fehler else 0)
