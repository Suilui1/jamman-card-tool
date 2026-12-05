# JamMan Card Tool 3.145.61

## Der JamMan Stereo bekommt seine eigenen Grenzen

Zwei Dinge unterschieden den Stereo bisher von den Solo-Pedalen — beide sind jetzt
berücksichtigt:

**99 statt 200 Plätze.** Der Stereo nimmt **99 Patches je Speicher** (intern und auf der
Karte), nicht 200. Das Werkzeug richtet sich nach dem Gerät: Stereo 99, Solo XT und Solo HD
200. Beim Aufspielen oberhalb der Grenze kommt eine klare Meldung statt eines Patches, den
das Pedal nicht annimmt.

**Eigenes Dateiformat.** Die Stereo-eigenen Dateien tragen `SettingsVersion 1`,
`AudioVersion 1` und ein `OriginID`. Die Vorlagen des Werkzeugs schreiben das jetzt für den
Stereo; für Solo XT und Solo HD bleibt es beim bisherigen Format, mit dem das Pedal den
Testpatch angenommen hat.

## Windows 11 ist geprüft

In einer virtuellen Maschine mit Microsofts Evaluierungsabbild (Windows 11 Enterprise,
Build 22621, x64) läuft der Selbsttest des Werkzeugs durch: Python 3.12, Tk 8.6, Tonprüfungen
ohne Befund; einzig die MP3-Umwandlung fehlte, weil in der VM kein ffmpeg installiert war.
Der **Pedalbetrieb über USB** ist unter Windows 11 nicht geprüft — das steht auch so in den
READMEs und auf der Werkzeugseite.

## Was noch offen ist

Ein über den Kartenleser geschriebener Patch verschwindet beim Einlegen in den Stereo
weiterhin. Ob das neue Format das behebt, zeigt der nächste Test am Gerät des Melders. Bis
dahin gilt: **Lesen** von Karte und internem Speicher funktioniert beim Stereo, **Schreiben
über USB** bleibt gesperrt.

## Gemessen

- Selbsttest auf dem MacBook (Intel): keine Befunde; Stereo-Grenze 99 und 200 geprüft.
- Veröffentlichung: 6 Dateien (rund 15 MB), jede von außen heruntergeladen und geprüft; Selbsttest ohne Befund.

## Nicht geprüft

- Der Pedalbetrieb über USB auf Windows 11 ist offen; ebenso die Abnahme der neuen
  Stereo-XML durch das Pedal selbst (nur am Stereo des Melders möglich).
