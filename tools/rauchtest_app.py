#!/usr/bin/env python3
"""Rauchtest auf der GEBAUTEN JamMan-App (13.12.2026).

Anlaß (Julius: »stichwort rauchtest«): Der CI-Rauchtest prüft die QUELLE; die gebaute
App (DMG/Programme) wurde nur von Hand gestartet (»204 startet hier«). Dieses Werkzeug
startet die App wirklich und fährt ihre Prüfungen:

  1. Fassung in der App-Quelle (programm/.jamman/jamman.py)
  2. Selbsttest der App (Ton, Testkarte, Sicherungsordner, Sprachen)
  3. Demo-Karte bauen, mit der App lesen (Patch-Liste)
  4. Ergebnis: bestanden / Befund

Zwei kürzere Wege gibt es für Umgebungen ohne Bildschirm und ohne Ton:
  --nur-start   Bündel, Fassung und --version (für die CI)
  --ohne-karte  Demo-Karte überspringen (in der CI fehlt werkzeuge/demo_karte.py)

Aufruf:  python3 tools/rauchtest_app.py [--app PFAD] [--nur-start] [--ohne-karte] [--erwartet FASSUNG]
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


def pruefe(ok: bool, was: str) -> bool:
    print(("  ok    " if ok else "  FEHLT ") + was)
    return ok


def main() -> int:
    p = argparse.ArgumentParser(description="Rauchtest der gebauten JamMan-App")
    p.add_argument("--app", default=str(STANDARD))
    p.add_argument("--nur-start", action="store_true",
                   help="nur Bündel, Fassung und --version prüfen (CI ohne Bildschirm und Ton)")
    p.add_argument("--ohne-karte", action="store_true",
                   help="Demo-Karte überspringen (kein werkzeuge/demo_karte.py, z. B. in der CI)")
    p.add_argument("--erwartet", default="",
                   help="Fassung, die das Paket tragen MUSS (z. B. 3.145.206) — fängt ein altes Paket")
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
    nummer = treffer.group(1).split()[0] if treffer else ""
    # Ein altes Paket in bau-mac/ würde sonst stillschweigend „bestehen": die App ist
    # mit sich selbst einverstanden, nur nicht mit der Quelle.
    if a.erwartet and not pruefe(nummer == a.erwartet,
                                 "Paket trägt %s (erwartet %s)" % (nummer or "—", a.erwartet)):
        befunde += 1

    if a.nur_start:
        print("— --version der App —")
        lauf = subprocess.run([str(exe), "--version"], capture_output=True, text=True, timeout=120)
        aus = (lauf.stdout + lauf.stderr).strip()
        print("  " + aus.replace("\n", "\n  "))
        if not pruefe(lauf.returncode == 0 and bool(nummer) and nummer in aus,
                      "--version nennt %s" % (nummer or "—")):
            befunde += 1
        print()
        print("Rauchtest der gebauten App: %s" % ("bestanden" if not befunde else "%d Befund(e)" % befunde))
        return 0 if not befunde else 1

    print("— Selbsttest der App —")
    # Feste Sprache: Dieser Rauchtest prüft die gebaute App, nicht die
    # Spracherkennung. Der Acht-Sprachen-Test läuft separat im Funktionstest.
    lauf = subprocess.run([str(exe), "selbsttest", "--sprache", "de"],
                          capture_output=True, text=True, timeout=300)
    aus = lauf.stdout + lauf.stderr
    print(aus[-3000:])
    fehler = [z for z in aus.splitlines() if z.strip().startswith("[FEHL]")]
    if not pruefe(lauf.returncode == 0 and not fehler,
                  "Selbsttest ohne Befunde (Rückgabe %d, %d Befundzeilen)"
                  % (lauf.returncode, len(fehler))):
        for zeile in fehler[:5]:
            print("    " + zeile.strip())
        befunde += 1
    # 13.12.2026: Der Selbsttest mischt Ton und Klick wirklich einmal (A).
    # Die Zeile beweist, daß dieser Weg im GEBAUTEN Bündel läuft.
    if not pruefe("Klick:" in aus, "Selbsttest meldet die Klick-Ausrichtung"):
        befunde += 1

    if a.ohne_karte:
        print("— Demo-Karte lesen —")
        print("  übersprungen (--ohne-karte)")
    else:
        print("— Demo-Karte lesen —")
        karte = Path(tempfile.mkdtemp(prefix="rauchtest-")) / "JamManSoloXT"
        demo = WURZEL.parent / "werkzeuge" / "demo_karte.py"
        if demo.is_file():
            bau = subprocess.run([sys.executable, str(demo), "--toene", str(karte)],
                                 capture_output=True, text=True, timeout=300)
            if bau.returncode != 0:
                print(bau.stdout + bau.stderr)
        else:
            print("  kein %s — Demo-Karte läßt sich hier nicht bauen" % demo)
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
