# 3.145.165 — Schreiben aufs Pedal, Abbrechen und Weitermachen, gemessene Eins

Diese Fassung sammelt alle Änderungen seit 3.145.99.

**Aufs Pedal schreiben ist jetzt geprüft.** Nach jeder Datei wird die Größe am
Pedal nachgelesen; stimmt sie nicht, sagt das Werkzeug es und schreibt nicht
weiter. Beim Aufspielen wird vorher gefragt, in welchen Speicher der Patch soll
(intern oder SD-Karte), und der Platz läßt sich bestimmen — ein belegter Platz
wird vorher gesichert. Bricht die Verbindung ab, bleibt kein halber Patch
liegen; ein unterbrochener Platz wird beim nächsten Verbinden zum Löschen
angeboten.

**Holen läuft nach einem Kabelziehen von selbst weiter.** Der Fortschritt springt
nicht mehr zurück, eine Unterbrechung wird gemeldet, und das Fenster verbindet
sich neu und holt nur die fehlenden Dateien nach — auch beim zweiten Mal. Der
Stop-Knopf wirkt dauerhaft.

**Tempo und Taktart.** Das Tempo wird mit drei Nachkommastellen angezeigt und
gespeichert, die Messung läuft mit einem Wartefenster und ohne Vorwerte als
Vorgabe. Halb und Doppelt schreiben den Wert ins Feld, die Grenze liegt bei 30
bis 300 BPM. Die Taktart wird als Vorschlag genannt, bei Unsicherheit mit
»(unsicher)« statt zu schweigen; die Gruppierung unterscheidet 3/4 von 6/8 und
4/4 von 8/8 (an 20 Aufnahmen: 17 von 20 richtig, vorher 5).

**Loop mit Vorspiel.** Fängt eine Loop-Aufnahme nicht mit der Eins an, setzt der
Klick bei der gemessenen Eins ein statt am Anfang.

**Bedienung.** Die Hilfezeile nennt nur noch Doppelklick, Esc und Rechtsklick;
darunter erklärt eine Legende die Wörter der Spalte »Wiedergabe«. Esc hält die
Wiedergabe an. Fehlertexte stehen in Klartext, der Leerzustand erklärt »Kopie«
und »Karte«, und die kurze Einblendung bei Unterbrechungen folgt jetzt dem
gewählten Farbsatz.

**Danke an Thomas** (Issue #6): Sein Bericht von einem echten JamMan Stereo unter
Linux zeigte, daß »Datei aufs Pedal« wirkungslos aussah — der Dialog ging hinter
dem Hauptfenster auf. Danke für die genaue Beschreibung — das ist in dieser
Fassung behoben.
