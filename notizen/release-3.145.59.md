# JamMan Card Tool 3.145.59

## Der neue Patch landet wahlweise am Ende

Bisher bekam ein aufgespielter Patch immer den **ersten freien Platz**. Auf einer Karte mit
Lücken stand er dadurch mitten in der Liste, und man mußte ihn suchen. Beim ersten Aufspielen
fragt das Werkzeug jetzt einmal, wohin der neue Patch soll:

- **Erster freier Platz** — füllt eine Lücke, wie bisher,
- **Am Ende anhängen** — höchste belegte Nummer plus eins.

Die Antwort wird gemerkt, die Frage kommt also nur einmal. Später ändern läßt sie sich in der
Einstellungsdatei (`patch_platz`) oder über die Befehlszeile mit `--am-ende`.

Zwei Grenzen sind eingebaut: Ans Ende geht nur, solange **weniger als 200 Plätze** belegt
sind — mehr nimmt das Pedal je Speicher nicht an; darüber erscheint eine Meldung statt eines
Patches außerhalb des Bereichs. Und **vorhandene Patches werden nie umbenannt**: es wird
allein der neue Ordner benannt. Das ist die Lehre aus dem 26.10.2026, als ein Umbennen aller
Ordner das Pedal dazu brachte, keinen Patch mehr zu erkennen.

**Am Pedal geprüft:** Ein so ans Ende gelegter Patch wurde auf einer Karte mit 35 Patches
angelegt, die Karte im Pedal neu eingelegt — das Pedal zeigt Platz 36 als belegt und spielt
den Ton, die Datei bleibt vollständig. Der Testpatch ist danach wieder gelöscht.

## Der Selbsttest meldet sein Ergebnis

Der Selbsttest druckte die Tonprüfung bisher nur. Jetzt **zählt** er den Befund, schreibt am
Ende „keine Befunde" oder die Zahl der Befunde und gibt einen Rückgabewert: 0 heißt grün,
1 heißt Befund. Ein Lauf, der irgendwo „FEHLER" druckt, kann damit nicht mehr als bestanden
gelten — auch nicht in einer Automatik.

## Solo HD: nur noch Belegtes

Die Belegtabelle nennt für den JamMan Solo HD nur noch, was tatsächlich geprüft ist: Lesen
und Schreiben auf der Karte über USB. Die frühere Angabe „geprüft wie Solo XT" ist weg —
das eigene Gerät meldet sich zwar als Solo XT und trägt dessen Werksloops, ob das bei jedem
Solo HD so ist, ist aber offen.

## Kleines

- Der Selbsttest prüft die Platzwahl mit (Lücke, Ende, Grenze 200) — auf allen drei Systemen.
