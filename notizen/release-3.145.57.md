# JamMan Card Tool 3.145.57

## Sicherungen am richtigen Ort

Wer seinen Sicherungsordner ausgelagert hat, kennt das: Der Ordner `JamMan-Sicherung` liegt im
Benutzerordner, daneben ein Finder-Alias, der auf die externe Platte zeigt — und das Werkzeug
schrieb in den lokalen Ordner. Jetzt **folgt es dem Alias**: die Sicherungen liegen dort, wo
sie hingehören. Ist die Platte nicht eingebunden, wird wie bisher lokal gesichert; nichts geht
verloren.

## Der Selbsttest räumt hinter sich auf

Der Selbsttest prüft das Werkzeug auf einer Wegwerf-Karte — sicherte aber in den **echten**
Sicherungsordner und hinterließ dort Kopien der Demo-Karte (bei einem Nutzer 22 GB). Jetzt
arbeitet er in einem eigenen Ordner und entfernt, was er anlegt.

## Demo-Kopien werden erkannt

`jamman.py aufraeumen --ziel <ordner> --schreiben` findet Sicherungen, die nur Daten der
Demo-Karte enthalten („Prüfname", „Example 0"), und entfernt sie. Echte Sicherungen bleiben
unangetastet.

## Wie diese Fassung geprüft wurde

- **10 Einzeltests** prüfen die Regeln und Helfer des Programms.
- **8 Tonprüfungen** laufen im Bau mit ffmpeg und ffprobe.
- **Linux:** das `.deb` wird entpackt, der Startbefehl und die Metadaten geprüft und das Fenster unter einer virtuellen Anzeige gestartet.
- **Testkarte:** eine Karte mit zwei Patches wird angelegt und gelesen; das Werkzeug muß beide finden.
- **Homebrew:** der Eintrag wird beim Veröffentlichen fortgeschrieben, damit `brew install` sofort wieder geht.
