# JamMan Card Tool 3.145.60

## Ein abgeschnittener Loop fällt jetzt auf

Eine Tonspur kann kürzer sein, als ihr eigener Dateikopf behauptet. Bisher zeigte das Werkzeug
dann die Länge aus dem Kopf — und merkte nichts. Genau das ist bei einem JamMan Solo HD
passiert: zwei Werksloops waren nur zu einem Drittel vorhanden, der Kopf nannte aber die volle
Länge, und auch die Herstellersoftware zeigte 17,9 Sekunden für 6 Sekunden Inhalt.

Jetzt vergleicht das Werkzeug den Kopf mit der wirklichen Dateigröße. Ist eine Datei zu kurz,
steht das in der Liste, als Hinweis über den Spalten und im Selbsttest:

> Tonspur unvollständig: 16269974 von 48809924 Bytes — sie bricht beim Abspielen ab

## Der Selbsttest sagt, was er gefunden hat

Der Selbsttest zählt seine Befunde jetzt mit — auch die der Karte. Vorher meldete er „keine
Befunde", auch wenn auf der Karte ein Loop abbrach. Am Ende steht das Ergebnis, und der
Rückgabewert ist 0 (grün) oder 1 (Befund).

## Der neue Patch landet wahlweise am Ende

Beim Aufspielen fragt das Werkzeug einmal, wohin der neue Patch soll:

- **Erster freier Platz** — füllt eine Lücke, wie bisher,
- **Am Ende anhängen** — höchste belegte Nummer plus eins.

Die Antwort wird gemerkt; über die Befehlszeile geht es mit `--am-ende`. Ans Ende geht nur,
solange weniger als 200 Plätze belegt sind. Vorhandene Patches werden **nie** umbenannt — es
bekommt allein der neue Ordner einen Namen.

**Am Pedal geprüft:** Ein so ans Ende gelegter Patch wurde auf einer Karte mit 35 Patches
angelegt, die Karte im JamMan Solo XT neu eingelegt — das Pedal zeigt Platz 36 als belegt,
spielt den Ton, und die Datei bleibt vollständig.

## Solo HD: nur Belegtes

Für den JamMan Solo HD nennt die Belegtabelle nur noch, was geprüft ist: Lesen und Schreiben
auf der Karte über USB. Ob jedes Solo HD sich über USB wie ein Solo XT meldet, ist offen.
