# JamMan Card Tool 3.145.58

## Die Kopie öffnet sich von selbst

Wer über USB den internen Speicher oder die Karte des Pedals auf den Rechner holt, mußte
danach noch einmal einen Knopf drücken und in einem zweiten Dialog bestätigen. Jetzt ist es
**eine Handlung**: „Ins Hauptfenster holen …" holt die Patches und zeigt sie sofort, das
Hauptfenster kommt nach vorn. Daneben steht „Im Dateimanager zeigen", sobald etwas geholt
wurde. Geholte Kopien stehen in der Reihenfolge der Plätze, so wie im Pedal.

## Das Ziel in einem Klick

Der Zielordner muß nicht mehr durch die Laufwerke gesucht werden: „Sicherungsordner" setzt
ihn auf den ausgelagerten Sicherungsordner, „Ziel ändern …" bleibt für alles andere. Ein
zweiter Klick auf „Pedal über USB" holt das Fenster wieder nach vorn.

## Sicherungen folgen der Auslagerung — auf jedem System

Bisher folgte das Werkzeug nur einem Finder-Alias (macOS). Jetzt wird auch eine symbolische
Verknüpfung aufgelöst, also unter Linux und Windows ebenso. Die Befehlszeile (`--ziel`,
`--sicherung`) folgt derselben Regel; sie hatte den festen Pfad als Vorgabe und legte beim
Aufruf durch die Bildprüfung wieder einen lokalen Sicherungsordner an.

## Firmware: nach dem Tausch zurücksetzen

Wer die Firmware von einem Pedal auf das andere schreibt, wird jetzt **vor** dem Schreiben
und **nach** dem Schreiben darauf hingewiesen: Pedal aus- und einschalten, danach auf die
Werkseinstellungen zurücksetzen (STORE halten, Strom einschalten, STORE loslassen, STORE
drücken, STORE halten bis »buS« erscheint). Der Tastenweg steht auch in den READMEs. Erst
danach ist der Zustand sauber.

## Der Selbsttest prüft mehr

Er prüft jetzt die Auslagerung des Sicherungsordners (Verknüpfung, Alias, keine Auslagerung,
fehlendes Ziel) und die Hilfsfunktionen des USB-Fensters (Ziel auflösen, Dateimanager,
Kopie erkennen). Seine Bedienprüfung funktioniert auch dort, wo kein Fenster sichtbar ist —
etwa in einer SSH-Sitzung unter Windows. Der blinde Fleck bleibt benannt: das USB-Fenster
selbst prüft nur ein Mensch mit Pedal.
