# JamMan Card Tool 3.145.63

## Auswerfen trifft nur noch die Karte

Der Knopf »Karte auswerfen« hängt einen **ganzen Datenträger** aus (`diskutil eject`).
Wurde statt einer JamMan-Karte ein Ordner auf einer anderen Platte geöffnet — etwa eine
Sicherung auf einer externen Festplatte —, verschwand diese Platte aus dem Finder.

Jetzt gilt: ausgeworfen wird **nur** ein Datenträger, auf dem der Ordner `JamManSoloXT`
liegt. Bei allen anderen kommt eine Meldung und es passiert nichts. Das gilt im Fenster
**und** in der Befehlszeile; im Fenster wird vorher gefragt.

## Nicht geprüft

- Das Auswerfen einer echten Karte wurde nicht erneut ausgeführt (die Sperre für andere
  Datenträger dagegen geprüft).
