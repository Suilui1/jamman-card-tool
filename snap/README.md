# JamMan Card Tool — Snap

Stand 18.12.2026: Quellstand 3.145.225. Revision 1 (3.145.222) wurde am
16.12.2026 eingereicht und wartet auf die manuelle Store-Prüfung; die
Store-Seite ist 404. Der Snap wurde zuvor als Revision x1 mit
`snap install --dangerous` unter snapd installiert und geprüft.

## Bauen

Die GitHub-Aktion `.github/workflows/snap.yml` wird von Hand gestartet
(`workflow_dispatch`) und legt die `.snap` als Artefakt ab.

Lokal gebaut mit Snapcraft 8.14.5 im Container `ghcr.io/canonical/snapcraft:8_core24`
(amd64). Ergebnis des neuen Baus: `jamman-card-tool_3.145.225_amd64.snap`.

## Was der Snap macht

- `base: core24`, `confinement: strict`, Name `jamman-card-tool`.
- Python, Tk, pyserial, ffmpeg/ffplay, gio (`libglib2.0-bin`), `udisks2` und
  `util-linux` kommen als stage-packages. Die Python-Laufzeit ist das Python 3.12
  der core24-Basis.
- Der Start ruft `.jamman/jamman.py` direkt auf; der Hilfe-Ordner und die READMEs
  liegen daneben, weil die App sie relativ zu `__file__` sucht.
- `HOME` bleibt das Snap-Home (`$SNAP_USER_DATA`); nur die Dateiauswahl wechselt
  ins echte Home. Der erste AppArmor-Test zeigte, dass die `home`-Schnittstelle
  versteckte Dateien wie `.jamman-werkzeug.cnf` im echten Home verweigert. Die
  Snap-Einstellungen und die Sicherungen unter `~/JamMan-Sicherung` liegen deshalb
  im Snap-Bereich; die alte `.deb`-Einstellung und die alten Sicherungen werden
  nicht automatisch übernommen.
- Der eingebaute Update-Weg (Hintergrundprüfung, „Neue Fassung holen") wird für
  Snap/Flatpak über `snap/patches/0001-store-updates.patch` abgeschaltet; snapd
  aktualisiert.
- Plug-Rechte: `removable-media` (Speicherkarte), `serial-port` (Pedal über USB) und
  `udisks2` sind **nicht automatisch verbunden** und müssen einmal mit
  `sudo snap connect jamman-card-tool:<plug>` freigegeben werden. Für `serial-port`
  braucht klassisches Ubuntu zusätzlich das experimentelle Hotplug
  (`sudo snap set system experimental.hotplug=true`); danach den von
  `snap interface serial-port` genannten Slot verbinden. Ohne Hotplug hat snapd auf
  klassischem Ubuntu keinen `serial-port`-Slot.

## Geprüft (16.12.2026, 3.145.222)

- Selbsttest unter Linux/Xvfb mit core24-Python 3.12.3: `funktionstest --ohne-audio`
  meldet **keine Befunde**; 45 Fensterknöpfe, Testkarte, Wellenform, Befehle und
  Sicherungen laufen durch.
- Die Update-Schaltfläche fehlt im Snap; die Hintergrundprüfung ist abgeschaltet
  (`0001-store-updates.patch`). Der Lauf hat das mitgeprüft.
- Version: `JamMan Card Tool 3.145.222 (15.12.2026)`.
- USB: Das aus dem Snap entpackte `greenglass.py` las ein angeschlossenes Pedal
  read-only: JamMan Solo XT an `/dev/ttyACM0`, Firmware 5632, 44,1 kHz, 2 Kanäle,
  16 Bit, interner Speicher. Beim AppArmor-Lauf war zusätzlich die SD-Karte
  eingelegt (31.151.680 KB, davon 29.716.112 KB frei).
- Nach `sudo snap set system experimental.hotplug=true` und Neustart erschien der
  Slot `snapd:jamman`; er ist mit dem Plug verbunden. In der Snap-Shell las
  `greenglass.py` das Pedal read-only samt eingelegter SD-Karte.
- Der erste Lauf unter snapd/AppArmor (Revision x1) meldete 16 Befunde:
  `PermissionError` auf `/home/suilui/.jamman-werkzeug.cnf`. Ursache: Die
  `home`-Schnittstelle verweigert versteckte Dateien im echten Home. Der Wrapper
  setzt `HOME` jetzt auf `$SNAP_USER_DATA`. Die neu installierte Fassung (weiterhin
  Revision x1) läuft unter AppArmor grün: `funktionstest --ohne-audio` meldet keine
  Befunde, 45 Knöpfe, Testkarte unter `/home/suilui/snap/jamman-card-tool/x1`.
- Das Pedal wurde unter AppArmor read-only gelesen; `serial-port` ist mit
  `snapd:jamman` verbunden, die SD-Karte im Pedal wird erkannt.
- Eine Speicherkarte im Lesegerät (`removable-media`) war nicht angeschlossen.

## Geprüft (18.12.2026, 3.145.225, Revision x2)

- Im CI gebaut (Lauf 50234792456), SHA-256
  `1253e14fdff731ea716dbef9ed897b15d55a0c841d9bd09617f478833477cb40`.
- Auf Ubuntu 26.04 unter snapd installiert; `funktionstest --ohne-audio` unter Xvfb:
  **keine Befunde**, 45 Fensterknöpfe, Testkarte, Wellenform, Befehle und Sicherungen
  laufen durch. Fassung 3.145.225 (17.12.2026), Python 3.12.3.
- Verbunden (manuell): `removable-media` und `udisks2`.

## Store

- Revision 1 (3.145.222) ist eingereicht und wartet auf die manuelle Prüfung
  (Store-Seite 404, Stand 18.12.2026).
- Test einer Speicherkarte im Lesegerät (`removable-media`) steht aus; Pedal und
  SD-Karte im Pedal sind unter AppArmor read-only geprüft.
- Entscheidung, ob strict mit manuellen Verbindungen bleibt oder ob classic für den
  Karten-/USB-Zugriff besser ist.
- Flathub: dort gelten die KI-Regeln; Manifest und Einreichung müssen von einem
  Menschen kommen.
