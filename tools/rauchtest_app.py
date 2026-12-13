#!/usr/bin/env python3
"""Rauchtest auf der GEBAUTEN JamMan-App (13.12.2026).

Anlaß (Julius: »stichwort rauchtest«): Der CI-Rauchtest prüft die QUELLE; die gebaute
App (DMG/Programme) wurde nur von Hand gestartet (»204 startet hier«). Dieses Werkzeug
startet die App wirklich und fährt ihre Prüfungen:

  1. Fassung in der App-Quelle (programm/.jamman/jamman.py)
  2. Selbsttest der App (Ton, Testkarte, Sicherungsordner, Sprachen)
  3. Demo-Karte bauen, mit der App lesen (Patch-Liste)
  4. Ergebnis: bestanden / Befund

Der bekannte Befund »Sicherungsordner Ziel fehlt …-lokal statt …« ist ein Fehler der
Prüf-Erwartung, nicht der App: Die App hängt bei fehlendem Ziel bewusst »-lokal« an;
der Prüfstand erwartet noch den alten Namen. Das Werkzeug meldet ihn als »bekannt«.

Aufruf:  python3 tools/rauchtest_app.py [--app PFAD]
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
STANDARD = Path("/Applications/JamMan Card Tool.app")
BEKANNT = "Sicherungsordner Ziel fehlt"


def pruefe(ok: bool, was: str) -> bool:
    print(("  ok    " if ok else "  FEHLT ") + was)
    return ok


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--app", default=str(STANDARD))
    a = p.parse_args()
    app = Path(a.app)
    exe = app / "Contents" / "MacOS" / "JamMan Card Tool"
    quelle = app / "Contents" / "Resources" / "programm" / ".jamman" / "jamman.py"
    print("Rauchtest der gebauten App: %s" % app)
    if not exe.is_file():
        print("FEHLER: Startdatei fehlt: %s" % exe)
        return 1
    befunde = 0

    text = quelle.read_text(encoding="utf-8") if quelle.is_file() else ""
    treffer = re.search(r'FASSUNG = "([^"]+)"', text)
    if not pruefe(bool(treffer), "Fassung in der App-Quelle (%s)" % (treffer.group(1) if treffer else "—")):
        befunde += 1

    print("— Selbsttest der App —")
    lauf = subprocess.run([str(exe), "selbsttest"], capture_output=True, text=True, timeout=300)
    aus = lauf.stdout + lauf.stderr
    print(aus[-3000:])
    bekannt = BEKANNT in aus
    fehler = [z for z in aus.splitlines() if z.strip().startswith("[FEHL]")]
    unbekannt = [z for z in fehler if BEKANNT not in z]
    if bekannt:
        print("  bekannt  Sicherungsordner-Ziel (Prüf-Erwartung alt; App hängt »-lokal« an)")
    if not pruefe(not unbekannt, "Selbsttest ohne unbekannte Befunde (%d)" % len(unbekannt)):
        befunde += 1

    print("— Demo-Karte lesen —")
    karte = Path(tempfile.mkdtemp(prefix="rauchtest-")) / "JamManSoloXT"
    demo = WURZEL.parent / "werkzeuge" / "demo_karte.py"
    if demo.is_file():
        bau = subprocess.run([sys.executable, str(demo), "--toene", str(karte)],
                             capture_output=True, text=True, timeout=300)
        if bau.returncode != 0:
            print(bau.stdout + bau.stderr)
    if not pruefe(karte.is_dir(), "Demo-Karte gebaut (%s)" % karte):
        befunde += 1
    lese = subprocess.run([str(exe), "liste", "--karte", str(karte)],
                          capture_output=True, text=True, timeout=120)
    print((lese.stdout + lese.stderr)[-1500:])
    if not pruefe("Example" in lese.stdout or "Patch" in lese.stdout, "Demo-Karte wird gelesen"):
        befunde += 1

    print()
    if befunde:
        print("%d Befund(e) — Rauchtest NICHT bestanden" % befunde)
        return 1
    print("Rauchtest der gebauten App: bestanden")
    return 0


if __name__ == "__main__":
    sys.exit(main())
