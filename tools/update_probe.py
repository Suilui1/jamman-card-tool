#!/usr/bin/env python3
"""Update-Probe: der ECHTE Update-Weg gegen einen lokalen Release-Server.

Warum es das gibt (9.12.2026, Julius: »installer und updater sind die
visitenkarte eines programs«): Der Update-Weg wurde bisher nur in Bausteinen
geprüft (pruefe_aktualisierung.py: Paketaufbau, Entpacken, Fassung lesen).
Nie lief er ganz: DMG laden, Bündel ersetzen, still neu starten. Zwei Fehler
vom 9.12. (zwei Fassungen nebeneinander; »[Errno 2]« beim Neustart) wären so
aufgefallen.

Was die Probe tut:
  1. baut ein Test-Bündel »Test.app« mit der AKTUELLEN Fassung (aus .jamman/)
  2. baut eine »neue« Fassung 9.9.9 und daraus eine DMG
  3. stellt einen lokalen Release-Server hin (JAMMAN_UPDATE_QUELLE)
  4. ruft den echten Befehl `jamman.py aktualisieren` im Test-Bündel auf
  5. prüft: Ziel = laufendes Bündel, alte Kopie weg, keine zweite Kopie in
     ~/Applications, Einstellungen erhalten, stiller Neustart angekommen,
     Fassung im Bündel stimmt

Die Umgebungsvariable HOME zeigt auf einen Temp-Ordner — die echten
Einstellungen und ~/Downloads des Nutzers bleiben unberührt.

Aufruf:
    python3 werkzeuge/update_probe.py
    python3 werkzeuge/update_probe.py --gegenprobe   # absichtlich kaputt → muß rot werden
    python3 werkzeuge/update_probe.py --behalten     # Temp-Ordner nicht löschen
    python3 werkzeuge/update_probe.py --gui          # echter GUI-Weg: Fortschritt, Hinweis, Neustart
"""
from __future__ import annotations

import argparse
import datetime
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent
# Zwei Lagen: im Arbeitsbereich liegt das Programm unter
# jamman-card-tool/.jamman/, im Repository selbst (tools/update_probe.py)
# direkt unter .jamman/. Eine Fassung des Skripts, beide Wege.
PROGRAMM = WURZEL / "jamman-card-tool" / ".jamman" / "jamman.py"
if not PROGRAMM.exists():
    PROGRAMM = WURZEL / ".jamman" / "jamman.py"
FASSUNG_NEU = "9.9.9"

# Wird bei --huelle an den Anfang von jamman.py gesetzt: Die neue Instanz (nach
# dem Neustart) schreibt den erreichten Start und beendet sich sofort — sonst
# öffnete die Probe ein Fenster. Nur bei Aufrufen OHNE »aktualisieren«.
_PROBE_KOPF = '''import os as _p_os, sys as _p_sys
if _p_os.environ.get("JAMMAN_PROBE") and "aktualisieren" not in _p_sys.argv:
    _p_ziel = _p_os.path.dirname(_p_os.path.dirname(_p_os.path.abspath(__file__)))
    with open(_p_os.path.join(_p_ziel, "neustart-erreicht.txt"), "a", encoding="utf-8") as _p_f:
        _p_f.write("erreicht %s\\n" % _p_sys.argv)
    raise SystemExit(0)
'''
befunde: list[str] = []


def sage(ok: bool, was: str, wert: str = "") -> None:
    print("  %-5s %s%s" % ("ok" if ok else "FEHLT", was, (" · " + wert) if wert else ""))
    if not ok:
        befunde.append(was)


def fassung_in(pfad: Path) -> str:
    try:
        text = pfad.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    m = re.search(r'FASSUNG\s*=\s*"([0-9][0-9.]*)', text)
    return m.group(1) if m else ""


def schreibe(pfad: Path, inhalt: str, modus: int | None = None) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text(inhalt, encoding="utf-8")
    if modus is not None:
        os.chmod(pfad, modus)


def baue_app(ziel: Path, fassung: str, gegenprobe: bool = False,
             huelle: Path | None = None, probe_marker: bool = False) -> Path:
    """Ein .app-Bündel mit Programm und Starter.

    Ohne ``huelle``: das alte Shell-Bündel (Starter ist JamMan-macOS.command).
    Mit ``huelle``: eine Kopie der PyInstaller-Hülle — dann startet das Bündel
    sich selbst, und der Neustart läuft über die eingefrorene Startdatei.
    """
    app = ziel / "Test.app"
    programm = app / "Contents" / "Resources" / "programm"
    if huelle is not None:
        shutil.copytree(huelle, app)
        (programm / ".jamman").mkdir(parents=True, exist_ok=True)
    else:
        (app / "Contents" / "MacOS").mkdir(parents=True)
        (programm / ".jamman").mkdir(parents=True)

    if huelle is None:
        schreibe(app / "Contents" / "Info.plist", """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleIdentifier</key><string>de.julius-k.jamman-probe</string>
<key>CFBundleName</key><string>JamManProbe</string>
<key>CFBundleExecutable</key><string>Test</string>
<key>CFBundlePackageType</key><string>APPL</string>
</dict></plist>
""")
        schreibe(app / "Contents" / "MacOS" / "Test", """#!/bin/sh
exec "$(dirname "$0")/../Resources/programm/JamMan-macOS.command"
""", 0o755)

        # Der Starter schreibt die Erreichung — so ist der stille Neustart meßbar.
        schreibe(programm / "JamMan-macOS.command", """#!/bin/sh
echo "erreicht $(date +%s) pid=$$" >> "$(dirname "$0")/neustart-erreicht.txt"
""", 0o755)

    text = PROGRAMM.read_text(encoding="utf-8")
    if probe_marker:
        text = _PROBE_KOPF + text
    text = re.sub(r'FASSUNG\s*=\s*"[^"]*"',
                  'FASSUNG = "%s (09.12.2026)"' % fassung, text, count=1)
    if gegenprobe:
        # Der alte Fehler vom 9.12.: _laufende_app() zeigt nicht auf das laufende
        # Bündel, sondern auf eine zweite Kopie in ~/Applications. Das Update
        # ersetzt dann die falsche — die Probe MUSS das bemerken.
        alt = "    return app_pfad(__file__)"
        neu = ('    return app_pfad(os.path.join(os.path.expanduser("~"), '
               '"Applications", "Test.app"))')
        if alt not in text:
            raise SystemExit("Gegenprobe: _laufende_app() nicht gefunden")
        text = text.replace(alt, neu, 1)
    schreibe(programm / ".jamman" / "jamman.py", text)
    greenglass = PROGRAMM.parent / "greenglass.py"
    if greenglass.exists():
        shutil.copy2(greenglass, programm / ".jamman" / "greenglass.py")
    return app


def baue_dmg(app_ordner: Path, dmg: Path) -> None:
    dmg.parent.mkdir(parents=True, exist_ok=True)
    volumen = "JamManProbe-%d" % os.getpid()
    lauf = subprocess.run(
        ["hdiutil", "create", "-volname", volumen, "-srcfolder", str(app_ordner),
         "-ov", "-format", "UDZO", str(dmg)],
        capture_output=True, text=True)
    if lauf.returncode != 0:
        raise SystemExit("DMG bauen gescheitert: %s"
                         % (lauf.stderr or lauf.stdout).strip()[:300])


class ReleaseServer:
    """Ein winziger Release-Server: /releases/latest und die DMG."""

    def __init__(self, dmg: Path, zip_datei: Path):
        self.dmg = dmg
        self.zip_datei = zip_datei
        aussen = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):      # bewußt: kein Protokollrauschen
                pass

            def do_GET(self):
                if self.path.rstrip("/").endswith("/releases/latest"):
                    daten = json.dumps({
                        "tag_name": "v" + FASSUNG_NEU,
                        "assets": [{
                            "name": "jamman-card-tool.zip",
                            "browser_download_url":
                                "http://127.0.0.1:%d/download/jamman-card-tool.zip"
                                % aussen.port,
                            "size": aussen.zip_datei.stat().st_size,
                        }],
                    }).encode("utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Content-Length", str(len(daten)))
                    self.end_headers()
                    self.wfile.write(daten)
                elif self.path.endswith("JamMan-Card-Tool-macos.dmg"):
                    self._sende_datei(aussen.dmg)
                elif self.path.endswith("jamman-card-tool.zip"):
                    self._sende_datei(aussen.zip_datei)
                else:
                    self.send_error(404)

            def _sende_datei(self, pfad: Path):
                daten = pfad.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Length", str(len(daten)))
                self.end_headers()
                self.wfile.write(daten)

        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.port = self.httpd.server_address[1]

    def start(self):
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        return "http://127.0.0.1:%d" % self.port

    def stop(self):
        self.httpd.shutdown()


def baue_zip(zip_datei: Path, fassung: str, probe_marker: bool = False) -> None:
    """Ein kleines, gültiges ZIP — nur damit die Asset-Angabe vollständig ist."""
    import zipfile
    text = PROGRAMM.read_text(encoding="utf-8")
    if probe_marker:
        text = _PROBE_KOPF + text
    text = re.sub(r'FASSUNG\s*=\s*"[^"]*"',
                  'FASSUNG = "%s (09.12.2026)"' % fassung,
                  text, count=1)
    with zipfile.ZipFile(zip_datei, "w") as z:
        z.writestr("jamman-card-tool-%s/.jamman/jamman.py" % fassung, text)


def _gui_lauf(temp: Path, alt: Path, home: Path, basis: str) -> int:
    """Der echte GUI-Weg: Knopf-Weg, Fortschritt, Hinweis, Neustart, Marke.

    Anlaß 13.12.2026: Die Probe prüfte bisher den CLI-Weg und setzte die Marke
    selbst ein — der GUI-Weg (Fortschritt, Hinweis, Marke, Instanzsperre) blieb
    ungeprüft. Genau dort standen 202/203 still.
    """
    import signal
    log = temp / "update.log"
    programm_alt = alt / "Contents" / "Resources" / "programm"
    exe = alt / "Contents" / "MacOS" / "JamMan Card Tool"
    env = dict(os.environ)
    env.update({"HOME": str(home), "JAMMAN_UPDATE_QUELLE": basis,
                "JAMMAN_UPDATE_TEST": "1", "JAMMAN_UPDATE_LOG": str(log)})
    for weg in ("JAMMAN_PROBE", "JAMMAN_KEIN_DIALOG"):
        env.pop(weg, None)
    print("4. GUI-Update im Test-Bündel (echter Knopf-Weg)")
    # Nicht auf das Ende des alten Fensters warten: Die Hülle kann als Starter
    # weiterleben, obwohl die Programm-Instanz fertig ist. Die Ereignis-Spur
    # entscheidet; den Testprozeß beenden wir danach.
    prozess = subprocess.Popen([str(exe)], cwd=str(programm_alt), env=env,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(120):
        text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
        if "hinweis_zu" in text and "marke_geschrieben" in text:
            break
        time.sleep(0.5)
    # NACHFRIST (13.12.2026): Die Instanzsperre wird erst nach dem Fensteraufbau
    # genommen. Wer den Prozeß bei »hinweis_zu« sofort beendet, schneidet
    # »sperre_umgangen« ab — derselbe Stand war dadurch einmal rot, einmal grün.
    # Deshalb bis zu 5 s weiterlesen, bis das letzte erwartete Ereignis da ist.
    for _ in range(20):
        text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
        if "sperre_umgangen" in text:
            break
        time.sleep(0.25)
    if prozess.poll() is None:
        # SIGTERM landet in TkMacOSXSignalHandler. Auf macOS 27.3 kollidiert
        # der Abbau im Signalhandler mit AppKit (os_unfair_lock recursively).
        # Test-Bündel und Test-HOME sind temporär; deshalb hart beenden.
        prozess.kill()
        prozess.wait(timeout=5)
    text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
    zeilen = [z.split("\t") for z in text.splitlines() if z.strip()]
    ereignisse = [z[1] for z in zeilen if len(z) >= 2]
    for was in ("gestartet", "fortschritt_auf", "neustart_gestartet",
                "hinweis_auf", "marke_geschrieben", "sperre_umgangen",
                "hinweis_zu"):
        sage(was in ereignisse, "Ereignis: %s" % was)
    sage("hinweis_timeout" not in ereignisse, "kein »nicht gestartet«")
    sage(any(len(z) >= 4 and z[1] == "gestartet" and z[3].startswith("9.9.9")
             for z in zeilen), "neue Fassung 9.9.9 gestartet")
    t_auf = t_zu = None
    for z in zeilen:
        if len(z) < 2:
            continue
        try:
            t = datetime.datetime.fromisoformat(z[0])
        except ValueError:
            continue
        if z[1] == "hinweis_auf":
            t_auf = t
        elif z[1] == "hinweis_zu":
            t_zu = t
    dauer = (t_zu - t_auf).total_seconds() if (t_auf and t_zu) else -1.0
    sage(dauer >= 1.5, "Hinweis blieb mindestens 1,5 s", "%.2f s" % dauer)
    sage(fassung_in(programm_alt / ".jamman" / "jamman.py") == FASSUNG_NEU,
         "Bündel trägt %s" % FASSUNG_NEU,
         fassung_in(programm_alt / ".jamman" / "jamman.py"))
    # Die neue Instanz läuft noch (Testfenster) — beenden.
    for z in zeilen:
        if len(z) >= 4 and z[1] == "gestartet" and z[3].startswith("9.9.9"):
            try:
                # Siehe oben: SIGTERM erzeugt im Test-Bündel einen Tk-Absturzbericht.
                os.kill(int(z[2]), signal.SIGKILL)
            except (OSError, ValueError):
                pass
    return 0 if not befunde else 1


def main() -> int:
    a = argparse.ArgumentParser(description="Update-Probe für das JamMan-Werkzeug")
    a.add_argument("--gegenprobe", action="store_true",
                   help="absichtlich falsches Ziel — die Probe muß rot werden")
    a.add_argument("--huelle", action="store_true",
                   help="die PyInstaller-Hülle prüfen statt des Shell-Bündels")
    a.add_argument("--migration", action="store_true",
                   help="Übergang altes Shell-Bündel -> Hülle prüfen")
    a.add_argument("--gui", action="store_true",
                   help="den echten GUI-Weg prüfen (Fortschritt, Hinweis, Neustart)")
    a.add_argument("--behalten", action="store_true",
                   help="Temp-Ordner nach dem Lauf nicht löschen")
    args = a.parse_args()

    if not sys.platform.startswith("darwin"):
        print("  ÜBERSPRUNGEN — die Probe braucht macOS (hdiutil/ditto).")
        return 0
    for werkzeug in ("hdiutil", "ditto"):
        if not shutil.which(werkzeug):
            print("  FEHLT — %s nicht gefunden" % werkzeug)
            return 1

    print("=" * 70)
    print("  UPDATE-PROBE%s" % ("  (GEGENPROBE: Ziel absichtlich falsch)" if args.gegenprobe else ""))
    print("=" * 70)
    temp = Path(tempfile.mkdtemp(prefix="update-probe-"))
    server = None
    try:
        home = temp / "home"
        home.mkdir()
        # Einstellung, die das Update überleben MUSS
        schreibe(home / ".jamman-werkzeug.cnf", "probe_marker=behalten\n")

        huelle = None
        if args.huelle or args.migration or args.gui:
            print("0. Hülle bauen (tools/baue_mac_huelle.sh)")
            lauf_huelle = subprocess.run(
                ["bash", str(WURZEL / "tools" / "baue_mac_huelle.sh"), str(temp / "huelle")],
                capture_output=True, text=True, timeout=1800)
            if lauf_huelle.returncode != 0:
                print("   Hülle konnte nicht gebaut werden:")
                print("   | " + (lauf_huelle.stderr or lauf_huelle.stdout or "").strip()[-400:])
                return 1
            huelle = temp / "huelle" / "JamMan Card Tool.app"
            print("   %s" % huelle)

        probe_marker = (args.huelle or args.migration) and not args.gui
        print("1. Test-Bündel bauen (Fassung %s)" % fassung_in(PROGRAMM))
        alt = baue_app(temp / "alt", fassung_in(PROGRAMM) or "3.145.173",
                       gegenprobe=args.gegenprobe,
                       huelle=(None if args.migration else huelle),
                       probe_marker=probe_marker)
        if args.gegenprobe:
            zweite = home / "Applications" / "Test.app"
            shutil.copytree(alt, zweite)
            print("   Gegenprobe: zweite Kopie in %s" % zweite)

        print("2. Neue Fassung %s und DMG bauen" % FASSUNG_NEU)
        baue_app(temp / "neu", FASSUNG_NEU,
                 huelle=(huelle if (args.huelle or args.migration or args.gui) else None),
                 probe_marker=probe_marker)
        dmg = temp / "release" / "JamMan-Card-Tool-macos.dmg"
        baue_dmg(temp / "neu", dmg)
        zip_datei = temp / "release" / "jamman-card-tool.zip"
        zip_datei.parent.mkdir(parents=True, exist_ok=True)
        baue_zip(zip_datei, FASSUNG_NEU,
                 probe_marker=probe_marker)

        print("3. Lokalen Release-Server starten")
        server = ReleaseServer(dmg, zip_datei)
        basis = server.start()
        print("   %s" % basis)

        if args.gui:
            return _gui_lauf(temp, alt, home, basis)

        print("4. Echten Update-Befehl ausführen")
        env = dict(os.environ)
        env.update({"HOME": str(home), "JAMMAN_UPDATE_QUELLE": basis,
                    "JAMMAN_KEIN_DIALOG": "1"})
        env.pop("JAMMAN_KEIN_UPDATE", None)
        programm_alt = alt / "Contents" / "Resources" / "programm"
        if args.huelle:
            befehl = [str(alt / "Contents" / "MacOS" / "JamMan Card Tool"), "aktualisieren"]
            env["JAMMAN_PROBE"] = "1"
        else:
            jamman_pfad = programm_alt / ".jamman" / "jamman.py"
            befehl = [sys.executable, str(jamman_pfad), "aktualisieren"]
            if args.migration:
                env["JAMMAN_PROBE"] = "1"
        lauf = subprocess.run(befehl, cwd=str(programm_alt),
                              env=env, capture_output=True, text=True, timeout=300)
        print("   Rückgabe %d" % lauf.returncode)
        for zeile in (lauf.stdout or "").strip().splitlines()[-4:]:
            print("   | %s" % zeile)
        if lauf.returncode != 0:
            print("   | %s" % (lauf.stderr or "").strip()[:400])

        print("5. Prüfen")
        programm_neu = alt / "Contents" / "Resources" / "programm"
        sage(lauf.returncode == 0, "Update-Befehl ohne Fehler")
        sage(fassung_in(programm_neu / ".jamman" / "jamman.py") == FASSUNG_NEU,
             "laufendes Bündel trägt %s" % FASSUNG_NEU,
             fassung_in(programm_neu / ".jamman" / "jamman.py"))
        sage(not Path(str(alt) + ".alt").exists(), "alte Kopie (.alt) ist weg")
        sage(not (home / "Applications").exists() or not (home / "Applications" / "Test.app").exists(),
             "keine zweite Kopie in ~/Applications")

        # Stiller Neustart: die Anforderung schreibt der Prozeß, die Erreichung
        # der Starter. Beides muß da sein — die zweite Datei kommt etwas später.
        sage((programm_neu / ".jamman" / "neustart-angefordert.txt").exists(),
             "Neustart angefordert")
        erreicht = programm_neu / "neustart-erreicht.txt"
        for _ in range(30):
            if erreicht.exists():
                break
            time.sleep(0.5)
        sage(erreicht.exists(), "stiller Neustart angekommen")
        if args.migration:
            _exe = alt / "Contents" / "MacOS" / "JamMan Card Tool"
            sage(_exe.exists(),
                 "Bündel ist jetzt die Hülle (eigene Startdatei, kein Shell-Skript)")

        # Einstellungen: die Datei ist unangetastet, der Marker noch da.
        cnf = home / ".jamman-werkzeug.cnf"
        inhalt = cnf.read_text(encoding="utf-8") if cnf.exists() else ""
        sage("probe_marker=behalten" in inhalt, "Einstellungen erhalten")

        print()
        beleg_dir = os.environ.get("JAMMAN_UPDATE_PROBE_BELEG", "")
        if beleg_dir:
            beleg = Path(beleg_dir)
            beleg.mkdir(parents=True, exist_ok=True)
            if args.gegenprobe:
                (beleg / "update-probe-gegenprobe.json").write_text(json.dumps({
                    "zeit": datetime.datetime.now().isoformat(timespec="seconds"),
                    "befunde": len(befunde),
                    "probe_wurde_rot": bool(befunde),
                }, ensure_ascii=False, indent=1), encoding="utf-8")
            else:
                (beleg / "update-probe.json").write_text(json.dumps({
                    "zeit": datetime.datetime.now().isoformat(timespec="seconds"),
                    "von": fassung_in(PROGRAMM),
                    "nach": FASSUNG_NEU,
                    "befunde": len(befunde),
                    "geprueft": ["Update-Befehl", "laufendes Bündel", "alte Kopie weg",
                                 "keine zweite Kopie", "Neustart angefordert",
                                 "stiller Neustart", "Einstellungen erhalten"],
                }, ensure_ascii=False, indent=1), encoding="utf-8")
        if args.gegenprobe:
            # Bei absichtlich falschem Ziel MUSS die Probe meckern. Tut sie es
            # nicht, ist sie blind — dann ist die GEGENPROBE gescheitert.
            erwartet_rot = len(befunde) > 0
            print("  %s Gegenprobe: die Probe hat den falschen Zielpfad bemerkt"
                  % ("ok" if erwartet_rot else "FEHLT"))
            if not erwartet_rot:
                print("  Die Probe war blind — sie hat trotz falschem Ziel »ok« gesagt.")
            return 0 if erwartet_rot else 1
        return 0 if not befunde else 1
    finally:
        if server is not None:
            server.stop()
        if args.behalten:
            print("\n  Temp-Ordner behalten: %s" % temp)
        else:
            shutil.rmtree(temp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
