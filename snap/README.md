# JamMan Card Tool — Snap

Stand 20.12.2026: Quellstand 3.145.231. Der Snap wird bei jedem Versions-Tag
automatisch gebaut; `.github/workflows/snap.yml` lässt sich zusätzlich von Hand
starten (`workflow_dispatch`). Öffentlich ist `jamman-card-tool` weiter 404;
zuletzt belegter Store-Prüfstand ist Revision 4 (3.145.225) in manueller Prüfung.
Snapcraft meldet derzeit `account-not-ready` (Ubuntu-One-Konto deaktiviert).

## Bauen

Die GitHub-Aktion `.github/workflows/snap.yml` startet bei jedem Versions-Tag
und baut die `.snap` als Artefakt. Von Hand (`workflow_dispatch`) lässt sie
sich ebenfalls starten.

Für lokale Vergleichsbaue wurde Snapcraft 8.14.5 im Container
`ghcr.io/canonical/snapcraft:8_core24` (amd64) verwendet; zuletzt am 18.12.2026
mit 3.145.225. Seit 20.12.2026 bauen die CI und die Ubuntu-Prüfung dieselbe
geprüfte Datei.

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

## Geprüft (18.12.2026, 3.145.225)

- Im CI auf `main` gebaut (Lauf 50236333772), SHA-256
  `2eea30aafe14f00fb094803549d044c438f9f2cb841bf3f6eaf68d1c4e745dc3`.
- Auf Ubuntu 26.04 unter snapd installiert; `funktionstest --ohne-audio` unter Xvfb:
  **keine Befunde**, 45 Fensterknöpfe, Testkarte, Wellenform, Befehle und Sicherungen
  laufen durch. Fassung 3.145.225 (17.12.2026), Python 3.12.3.
- Verbunden (manuell): `removable-media` und `udisks2`.

## Geprüft (20.12.2026, 3.145.229)

- CI-Bau auf `main` (Workflow `snap.yml`, Lauf 50562206722): success.
  `jamman-card-tool_3.145.229_amd64.snap`, 147 296 256 Bytes, SHA-256
  `da67bc77102cf18b9b91cb0ecb27bd33ca5c450a5e459a66675e2e14b739e3ce`.
- Auf Ubuntu 26.04 unter snapd installiert (Revision x5);
  `xvfb-run -a jamman-card-tool funktionstest --ohne-audio`:
  **keine Befunde**, 44 Fensterknöpfe.
- Der Store-Upload ist noch gesperrt (`account-not-ready`); diese Fassung ist
  nicht eingereicht.

## Geprüft (20.12.2026, 3.145.231)

- CI-Bau am Tag `v3.145.231` (Workflow `snap.yml`, Lauf 50639898592): success.
  `jamman-card-tool_3.145.231_amd64.snap`, 147 316 736 Bytes, SHA-256
  `58e102480ab11b6a0f53011bec2531a628a2cc3e9e3a44d3abd90a43adce0aec`.
- Auf Ubuntu 26.04 unter snapd als Revision x6 installiert;
  `xvfb-run -a jamman-card-tool funktionstest --ohne-audio`:
  **keine Befunde**, 44 Fensterknöpfe.
- Der Store-Upload ist weiter gesperrt (`account-not-ready`); diese Fassung ist
  nicht eingereicht.

## Store

- Öffentlich ist `jamman-card-tool` nicht veröffentlicht (Store-Seite und API
  HTTP 404, Stand 20.12.2026).
- Letzter belegter Stand: Revision 4 (3.145.225) wartet auf die manuelle
  Store-Prüfung. Snapcraft meldete am 20.12.2026 `account-not-ready`
  (Ubuntu-One-Konto deaktiviert); die Support-Anfrage vom 18.12. läuft.
- Test einer Speicherkarte im Lesegerät (`removable-media`) steht aus; Pedal und
  SD-Karte im Pedal sind unter AppArmor read-only geprüft.
- Entscheidung, ob strict mit manuellen Verbindungen bleibt oder ob classic für den
  Karten-/USB-Zugriff besser ist.
- Flathub: dort gelten die KI-Regeln; Manifest und Einreichung müssen von einem
  Menschen kommen.
