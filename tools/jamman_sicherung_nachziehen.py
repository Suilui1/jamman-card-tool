#!/usr/bin/env python3
"""Holt lokale JamMan-Sicherungen auf die Platte „KrausemusiK", sobald sie da ist.

Hintergrund (10.12.2026, Julius): Die Sicherungen des JamMan-Werkzeugs gehen
über den Symlink ~/JamMan-Sicherung auf die Platte KrausemusiK. Ist sie nicht
eingebunden, sichert das Werkzeug lokal in ~/JamMan-Sicherung-lokal (Fallback
in jamman.py). Dieses Skript läuft regelmäßig und beim Einbinden:

  1. Zielplatte suchen — auf jeder Plattform:
       macOS    /Volumes/KrausemusiK
       Linux    /media/<benutzer>/KrausemusiK, /run/media/<benutzer>/KrausemusiK,
                /mnt/KrausemusiK
       Windows  jeder Laufwerksbuchstabe, auf dem KrausemusiK liegt
     Mit --ziel PFAD läßt sich das Ziel ausdrücklich angeben.
  2. Ist die Platte nicht da: nichts tun (Rückgabe 0).
  3. Sonst: jede lokale Sicherung kopieren.
  4. Byte-genau vergleichen (SHA-256 je Datei).
  5. Erst nach bestandener Prüfung die lokale Kopie löschen.
  6. Beleg schreiben (notizen/belege/jamman-sicherung-nachgezogen.json).

Aufruf:
    python3 werkzeuge/jamman_sicherung_nachziehen.py [--probe] [--ziel PFAD]

Automatik (Anleitung: notizen/jamman-sicherung-automatik.txt):
    macOS    launchd, WatchPaths /Volumes + alle 300 s (eingerichtet)
    Linux    systemd-Timer oder cron, z. B. alle 5 Minuten
    Windows  Aufgabenplanung, Trigger „bei Anmeldung" + alle 5 Minuten
"""
from __future__ import annotations

import hashlib
import json
import shutil
import string
import sys
from datetime import datetime
from pathlib import Path

ORDNER = "JamMan-Sicherung"
QUELLE = Path.home() / "JamMan-Sicherung-lokal"
BELEG = Path(__file__).resolve().parent.parent / "notizen" / "belege" / "jamman-sicherung-nachgezogen.json"


def finde_ziel(ausdruecklich: str | None = None) -> Path | None:
    """Sucht die Platte KrausemusiK auf jeder Plattform (10.12.2026)."""
    if ausdruecklich:
        p = Path(ausdruecklich).expanduser()
        return p if p.is_dir() else None
    # 1. Das Ziel steht im Symlink ~/JamMan-Sicherung — Name und Platte sind frei.
    link = Path.home() / ORDNER
    if link.is_symlink():
        ziel = link.resolve()
        if ziel.is_dir():
            return ziel
    # 2. Ist der Symlink tot: auf den Laufwerken nach dem Ordner suchen (der
    #    Ordnername ist frei wählbar, Vorgabe ist "JamMan-Sicherung").
    kandidaten: list[Path] = []
    if sys.platform.startswith("win"):
        for buchstabe in string.ascii_uppercase:
            laufwerk = Path(f"{buchstabe}:\\")
            if laufwerk.exists():
                kandidaten.append(laufwerk / ORDNER)
    elif sys.platform == "darwin":
        try:
            for eintrag in Path("/Volumes").iterdir():
                kandidaten.append(eintrag / ORDNER)
        except OSError:
            pass
    else:
        for basis in ("/media", "/run/media", "/mnt"):
            try:
                for eintrag in Path(basis).iterdir():
                    kandidaten.append(eintrag / ORDNER)
            except OSError:
                continue
    for k in kandidaten:
        if k.is_dir():
            return k
    return None


def _shas(ordner: Path) -> dict[str, str]:
    """SHA-256 je Datei, Pfad relativ zum Ordner."""
    ergebnis: dict[str, str] = {}
    for p in ordner.rglob("*"):
        if p.is_file():
            ergebnis[str(p.relative_to(ordner))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return ergebnis


def _kopiere(quelle: Path, ziel: Path) -> None:
    """Kopiert einen Ordner; vorhandene Ziele werden überschrieben."""
    if ziel.exists():
        shutil.rmtree(ziel)
    shutil.copytree(quelle, ziel)


def main() -> int:
    probe = "--probe" in sys.argv
    ausdruecklich = None
    if "--ziel" in sys.argv:
        stelle = sys.argv.index("--ziel")
        if stelle + 1 < len(sys.argv):
            ausdruecklich = sys.argv[stelle + 1]
    ziel = finde_ziel(ausdruecklich)
    if ziel is None:
        print("KrausemusiK ist nicht eingebunden — nichts zu tun.")
        return 0
    if not QUELLE.is_dir():
        print("Kein lokaler Fallback vorhanden — nichts zu tun.")
        return 0
    eintraege = sorted(p for p in QUELLE.iterdir() if p.is_dir())
    if not eintraege:
        print("Fallback ist leer — nichts zu tun.")
        return 0
    if probe:
        print(f"Ziel: {ziel}")
        print(f"{len(eintraege)} Sicherung(en) würden kopiert:")
        for e in eintraege:
            print("  ", e.name)
        return 0

    nachgezogen: list[str] = []
    fehler: list[str] = []
    for e in eintraege:
        zielordner = ziel / e.name
        try:
            _kopiere(e, zielordner)
            if _shas(e) != _shas(zielordner):
                fehler.append(e.name)
                continue
            shutil.rmtree(e)
            nachgezogen.append(e.name)
        except OSError as ausnahme:
            fehler.append(f"{e.name}: {ausnahme}")

    if nachgezogen:
        BELEG.parent.mkdir(parents=True, exist_ok=True)
        alt = []
        if BELEG.is_file():
            try:
                alt = json.loads(BELEG.read_text(encoding="utf-8")).get("laeufe", [])
            except (json.JSONDecodeError, OSError):
                alt = []
        alt.insert(0, {
            "zeit": datetime.now().isoformat(timespec="seconds"),
            "system": sys.platform,
            "ziel": str(ziel),
            "nachgezogen": nachgezogen,
            "fehler": fehler,
        })
        BELEG.write_text(json.dumps({"laeufe": alt[:20]}, ensure_ascii=False, indent=1),
                         encoding="utf-8")

    for n in nachgezogen:
        print(f"nachgezogen: {n}")
    for f in fehler:
        print(f"FEHLER: {f}", file=sys.stderr)
    print(f"{len(nachgezogen)} nachgezogen, {len(fehler)} Fehler.")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
