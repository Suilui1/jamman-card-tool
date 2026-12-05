# JamMan Card Tool 3.145.62

## Ganze Sicherungen zurückholen — mit Blick auf den Inhalt

Bisher ließ sich eine vollständige Sicherung nur in der Befehlszeile zurückspielen. Jetzt
gibt es dafür einen Knopf im Fenster »Pedal über USB«, und man sieht vorher, was kommt:

- **Auswahl:** alle vollständigen Sicherungen mit Datum und Anzahl der Patches.
- **Titelliste:** alle Titel der gewählten Sicherung, scrollbar.
- **`+` vor einem Titel:** dieser Platz liegt nicht auf der Karte und wird neu angelegt.
- **Vorher gesichert:** der jetzige Stand wird automatisch gesichert.

## Warnung, wenn die Sicherung älter ist

Beim Zurücknehmen eines einzelnen Patches kann eine **ältere** Aufnahme die neuere
überschreiben. Das Werkzeug fragt jetzt ausdrücklich nach, statt es still zu tun. Bisher war
nicht zu sehen, woher die Aufnahme stammt.

## Der Ton-Import ist sichtbar

Beim Holen über USB erscheint ein eigenes Fortschrittsfenster:

    Hole Ton 7 von 36 — Patch07 · 143,2 von 300,5 MB · noch etwa 12 min

Es zeigt den Fortschritt **innerhalb** jeder Aufnahme, die übertragene Menge und eine
Zeitschätzung. Ein **Stop**-Knopf bricht sauber ab und meldet, wieviele Patches geholt
wurden. Beim Schließen des Fensters kommt eine Rückfrage, damit kein Lauf unbemerkt abbricht.

## Die Arbeitskopie wird benannt

Die Statuszeile zeigt jederzeit:

    Kopie: 33 Patches, 33 mit Ton, 1,3 GB

Damit ist auf einen Blick zu sehen, ob eine Kopie vollständig ist.

## Klare Meldung, wenn das Ziel fehlt

Ist der Abholort nicht erreichbar — etwa eine nicht angeschlossene Platte —, sagt das
Werkzeug das jetzt und weicht auf einen vorhandenen Ordner aus, statt mit einer
unverständlichen Systemmeldung abzubrechen.

## Kein toter Platz mehr

Beim Schreiben auf das Pedal prüft das Werkzeug, ob der Ordner überhaupt ein Patch ist
(`patch.xml`). Fehlt sie, fragt es nach — ein solcher Platz wäre im Pedal unlesbar.
Beim **Löschen** eines Platzes kann vorher eine Sicherung angelegt werden.

## Selbsttest erweitert

Der Selbsttest prüft zusätzlich die Zielprüfung, die Liste der vollständigen Sicherungen und
den Stand der Arbeitskopie.

## Nicht geprüft

- Der Ton-Import über USB wurde am Pedal geprüft, aber nicht auf Windows und Linux.
- Android ist nicht betroffen (eigenes Programm).
