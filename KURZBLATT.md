# Kurzblatt — JamMan Card Tool

**Zum Weitergeben:** Diese Seite ist absichtlich selbsttragend. Wer sie in eine
neue Sitzung kopiert, kann sofort arbeiten. Stand: 8.12.2026, abends.

## Was das Werkzeug ist

Ein Fensterprogramm (Python + Tk) für die Speicherkarten von DigiTech-JamMan-
Pedalen (Solo XT, Stereo, Delay): Patches anhören, tauschen, beschriften,
Tempo messen, Audiodateien aufs Pedal legen, Karten sichern.

```
jamman-card-tool/.jamman/jamman.py   die Anwendung (rund 31.000 Zeilen, eine Datei)
jamman-card-tool/.jamman/beat_finden.py   Tempomessung
jamman-card-tool/.jamman/docs/       die Fensterbilder der Website
```

Fassung: Konstante `FASSUNG` in `jamman.py` (z. B. `"3.145.99 (08.12.2026)"`),
Änderungsliste in `Hilfe-Help-Aide-Ayuda-帮助/CHANGELOG.md`. Acht Sprachen über
das Wörterbuch `SPRACHEN` und die Übersetzungstabelle `TEXTE` mit `T()` als
Zugriff.

## Die drei Schreibregeln (gelten überall im Code)

1. **Nie ohne Sicherung schreiben** — vor jeder Änderung an Karte oder Pedal
   wird der betroffene Teil gesichert.
2. **Nie halb schreiben** — in eine `.part`-Datei schreiben, prüfen, dann mit
   `os.replace` umbenennen.
3. **Vorhandene Namen gehören dem Gerät** — Patch-Ordner werden **nie** umbenannt
   (einmal passiert, das Pedal erkannte keinen Patch mehr); geändert wird nur die
   Zuordnung in `patch.xml`.

## Die fünf Dateien, die man vor der ersten Änderung liest

```
AGENTS.md                              die Arbeitsregeln (wird automatisch geladen)
notizen/uebergabe-<datum>.txt          Stand, offene Punkte, neue Regeln (neueste!)
jamman-card-tool/ARCHITEKTUR.md        wie der Code gebaut ist
notizen/funktionen.txt                 Merkmalsregister: Merkmal → Datei
notizen/entscheidungen.txt             warum etwas so ist (neueste oben)
```

## Prüfen und Bauen (der Pflichtablauf)

```
python3 werkzeuge/bau_sperre.py --sammeln "<Fehler, wo gesehen>"
python3 werkzeuge/bau_sperre.py --liste            # Offenes vorlegen
python3 werkzeuge/bau_sperre.py --freigeben "<sein Wort>"
werkzeuge/bauen.sh                                  # bricht ohne Freigabe ab
./pruefen.sh                                        # alle Abschnitte, 21b startet die gebaute App
python3 werkzeuge/texte_pruefen.py                  # Übersetzungen
python3 werkzeuge/was_muss_neu.py                   # welche Plattform wirklich neu
```

**Erst sammeln, dann EIN Bau** — nicht nach jeder Einzelkorrektur bauen.

**Der Rauchtest in Abschnitt 21b** hängt das neueste Paket aus `bau-mac/` ein und
startet die App darin wirklich (Selbsttest + Demo-Karte). In der CI läuft davon nur
`--nur-start` (Bündel, Fassung, `--version`) — der Läufer hat keinen Bildschirm und
keinen Ton. Gebaut wird aus dem **Arbeitsordner** heraus: `sh jamman-card-tool/tools/baue_mac_dmg.sh bau-mac`
schreibt `bau-mac/` im Arbeitsordner. Genau diesen Ordner lesen Abschnitt 21b und
`werkzeuge/veroeffentliche_fassung.py` (MAC_PAKETE_DIR). Ein Bau nach
`jamman-card-tool/bau-mac` zählt dort nicht — am 15.12.2026 meldete der Rauchtest
deshalb noch 3.145.219, obwohl 3.145.221 gebaut war.

**Wenn der macOS-Läufer hängt** (Warteschlange länger als etwa **5 Minuten**;
Julius, 17.12.2026), nicht warten: DMG und PKG lokal bauen
(`sh tools/baue_mac_dmg.sh /tmp/macbau`, prüft
die Fassung im Bündel) und selbst an die Veröffentlichung hängen
(`gh api -X POST https://uploads.github.com/repos/SUILUI1/…/releases/<id>/assets?name=<datei>
--input <datei>`). Wird der Läufer später doch frei, hängt die Automatik ihre
eigenen Pakete mit `--clobber` daneben — gleicher Stand. Danach **nachprüfen**:
`artefakt_pruefen.py`, `release_pruefen.py`, und den Stick mit den Dateien AUS
DER VERÖFFENTLICHUNG neu füllen (nicht mit den lokal gebauten).
**Vor dem Bau prüfen, ob der grüne Beleg überhaupt erreichbar ist:** Abschnitte
10/18/19 von `pruefen.sh` vergleichen mit der *veröffentlichten* Fassung und
können erst nach der Veröffentlichung grün werden. Ist der Beleg nicht
erreichbar, Julius vorher fragen (AGENTS.md 0.004).

**Linux-Tk ist ein eigener Pflichtbeweis (17.12.2026).** Der lokale `./pruefen.sh`
läuft auf macOS und prüft nicht das Linux-X11-Verhalten. Der Job
„Selbsttest (Tk unter xvfb)“ in `.github/workflows/pruefen.yml` ist der echte
Linux-Test. Vor einem Tag muss dieser Job auf demselben Commit grün sein; ein
grüner Mac-Lauf ersetzt ihn nicht. Anlaß: Ein `<Configure>`-Callback brach unter
Linux/xvfb mit TypeError ab, während lokal alles grün war; 3.145.225 behebt es.

**CI selbst nachsehen (17.12.2026).** Nach jedem Push und jeder Veröffentlichung
den Status des betroffenen Commits mit `gh run list` und `gh run view` prüfen;
nicht auf einen Screenshot warten. Rote Läufe trennen in Testfehler, Timeout
oder Abbruch; einen abgebrochenen Job bei Bedarf neu anstoßen.

**Timeout-Neustart nur, nie ein roter Test-Retry (17.12.2026).** Einen wegen
Zeitlimits abgebrochenen Job (`cancelled`/`timed_out`, z. B. Update-Probe nach
15 Minuten) darf der Wächter einmal mit `gh run rerun <id> --failed` neu
starten. Bei `failure` eines Tests oder Linters wird nicht wiederholt: Ursache
ansehen, melden, beheben.

**main ist geschützt (17.12.2026).** Seit dem Abend läuft jede Änderung über
Cutoff. Jede Änderung braucht einen Pull Request (0 fremde Freigaben, Solo-Repo)
und drei grüne Pflichtchecks: „Selbsttest (Tk unter xvfb)“,
„Selbsttest (Windows)“, „Linter (ruff)“. Der Branch muss aktuell sein; Force-Push
und Löschen sind gesperrt, auch für Administratoren. Folge: Der bisherige
Direkt-Push in `veroeffentliche_fassung.py` (Schritt 4) ist blockiert und muss vor
dem nächsten Release auf den PR-Weg umgestellt werden.

Quellprüfung ohne Bau:

```
python3 -m py_compile .jamman/jamman.py
python3 -m ruff check .jamman/jamman.py
python3 -m pytest -q tests
python3 .jamman/jamman.py funktionstest --sprache de     # Selbsttest (~2 min)
```

## Sichtprüfung: nur Demo-Karte, nur Fenster

```
python3 werkzeuge/demo_karte.py                          # baut /tmp/demo-karte
python3 werkzeuge/sichtpruefung.py --karte /tmp/demo-karte/JamManSoloXT \
        --foto /tmp/bild.png --sprache de
```

**Niemals eine echte Karte fotografieren** — Bilder gehen an den Modellanbieter.
Bilder vor dem Veröffentlichen ansehen (Namen, Pfade, Fassungsnummern).

## Öffentlich antworten: nur mit Julius' OK

Alles, was unter seinem Namen hinausgeht (Issue-Kommentar, Mail, Beitrag,
Seite), wird **erst als Entwurf vorgelegt** und erst nach ausdrücklichem OK
abgeschickt. Mechanisch erzwungen: `@local/voe-riegel` verlangt ein frisches OK
(`werkzeuge/oeffentlich_ok.py "<sein Wort>"`). Ankündigungen: deutsch in
`notizen/release-<fassung>.md`, englisch in `-en.md`, auf GitHub die englische,
**keine** Zitate oder internen Erwägungen darin (`grep -c "Julius"` → 0).

## Windows testen (nur wenn Julius es sagt)

Sein Laptop: `Julius@192.168.1.199` (SSH-Schlüssel). Werkzeug installiert unter
`C:\Users\Julius\AppData\Local\Programs\JamMan Card Tool`; Python 3.12;
`ffmpeg`/`ffplay` vorhanden. Fenster müssen über eine **geplante Aufgabe in
seiner Sitzung** gestartet werden (`Register-ScheduledTask … -LogonType
Interactive`), sonst bleiben sie unsichtbar. Meßwerte schreibt man am besten
vom Programm selbst in eine Logdatei — Tk meldet unter Windows die Höhe des
*primären* Bildschirms (800), die wirkliche Arbeitsfläche kann kleiner sein.

## Stand 8.12.2026, abends

- **3.145.165 veröffentlicht** (Sammelfassung seit 3.145.99: Schreibprüfung über
  USB, Fortsetzen nach Abbruch, BPM mit drei Stellen, Taktart mit Gruppierung,
  Hilfezeile mit Legende, Esc hält an, Loop mit Vorspiel). Pakete: ZIP, deb,
  Windows-Setup, DMG, PKG. Seiten, Bilder, GitHub-Pages-Fassung und Stick sind
  nachgezogen. Übergabe: `notizen/uebergabe-2026-12-08-abend.txt`.
- **Belegt:** Windows 3.145.97 → 3.145.165 (nicht erhöht installiert;
  `notizen/belege/windows-3.145.165.json`), Pedal über USB gelesen (305
  Einträge); Ubuntu 26.04: Fassung, Karte, sieben Tonprüfungen.
- Bausperre: zurückgesetzt (bereit für die nächste Runde).
- **Offen:** der Riegel verlangt einen grünen Beleg, den Abschnitt 10/18/21 vor
  der Veröffentlichung unmöglich machen (siehe Übergabe, Teil C).
