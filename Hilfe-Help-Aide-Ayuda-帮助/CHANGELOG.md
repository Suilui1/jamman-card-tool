## 3.145.262 — 2026-12-24

- **Windows: kein ffmpeg-Konsolenfenster mehr:** Beim Scrollen in der Wellenform
  blitzte auf Windows kurz ein schwarzes Fenster auf — ffmpeg wurde ohne
  CREATE_NO_WINDOW gestartet. Jetzt starten ffmpeg und ffprobe lautlos. Der
  Selbsttest prüft das mit („ffmpeg ohne Konsolenfenster: ok“).
- **Intel-Mac: USB-Schreiben hängt nicht mehr:** Beim Schreiben aufs Pedal blieb
  der Vorgang nach dem Senden eines Rahmens in `tcdrain` hängen. Auf macOS wartet
  der USB-Weg jetzt nicht mehr darauf und schreibt in 1024-Byte-Stücken.

## 3.145.261 — 2026-12-24

- **Tempo, Taktart und Klick laufen beim Weiterspielen mit:** Jeder Abschnitt
  übernimmt sein eigenes gespeichertes Tempo und seine Taktart; hat er keins,
  bleibt der gemessene Wert. Mit „Klick hörbar“ liegt der Klick für jeden
  Abschnitt passend dabei.
- **Wellenform mit der Maus ziehen:** In der kleinen Wellenform im Hauptfenster
  setzt Klicken und Ziehen den Cursor, Loslassen springt dorthin. Die
  Pfeiltasten gingen schon.

## 3.145.260 — 2026-12-24

- **Klarer Einstieg:** „Karte wählen“ und „Neu einlesen“ stehen jetzt oben im
  Hauptfenster — der Hinweis im leeren Zustand verwies zuvor auf Knöpfe, die
  nur im Unterfenster lagen.
- **„Karte & Bearbeiten“** statt „Wellenform & Tempo“ (Knopf und Fenstertitel).
- **Klarere Speichern-Namen:** „Einstellungen für den Patch speichern …“ statt
  „Änderungen am markierten Patch anwenden …“; „Tempo & Taktart speichern“
  statt „Tempo speichern“.
- **Taktart:** Felder sind als „Taktart (Zähler / Nenner)“ beschriftet; der
  Vorschlag heißt „Taktart 8/4 übernehmen“ und steht in einer eigenen Zeile
  (vorher wurde er rechts abgeschnitten). Denselben Knopf gibt es auch im
  Hauptfenster. „Klick hörbar“ ist auch im Wellenform-Fenster schaltbar.
- **„Suchen“** statt „Suchtext …“.
- **Hauptwellenform:** Der rote Wiedergabe-Cursor läuft dort jetzt mit.

**Hinweis:** Wenn nichts Gravierendes auftaucht, mache ich bis Januar eine Pause vom Bauen.
## 3.145.259 — 2026-12-24

- **„Wellenform & Tempo“ hat gesunde Größen:** Höhe aus dem Inhaltsbedarf (macOS
  1200×677, Ubuntu 1200×597, Windows 1200×602), Breite bis 1200 — die Welle bleibt
  breit. Die Wellen-Leinwand ist doppelt so hoch (168 px, bei knappem Schirm 108 px).
- **Cursor läuft flüssig:** Takt von 300 ms (Kette 120 ms) auf 16 ms gesetzt. Gemessen:
  ~290–350 Positions-Updates in 6 s, größte Lücke 19–24 ms; auch bei Zoom und beim
  Ausschnitt-Mitziehen.
- **Scrollbalken im dunklen Design dunkel:** Alle 10 Aufrufstellen auf ttk.Scrollbar mit
  clam-Stil; im Tag-Design werden sie hell und folgen der Darstellung.
- **Selbsttest erweitert:** Er öffnet jetzt auch Selbsttest-Bericht, Anleitung,
  „Datei teilen“ und „Setlists anpassen“ und protokolliert bei jedem Dialog Titel,
  Ist- und Bedarfsgröße.

## 3.145.258 — 2026-12-24

- **„Weitere Befehle“ → „Reihenfolge“ war auf Windows und Ubuntu leer:** Auf
  kleinen Bildschirmen (Skala unter 0,95) wurde die Reihe mit „▲ nach oben“,
  „▼ nach unten“, „Tauschen“, „Freie Plätze nachrücken“ und „Rückgängig“ gar
  nicht erst gebaut — die Namen fehlten in der Knopfverwaltung. Die fünf Knöpfe
  werden jetzt immer angelegt und erscheinen damit auch im Reihenfolge-Fenster.
- **Reihenfolge-Logik nachgezogen:** „Rückgängig“ ist dort nur aktiv, wenn eine
  Verschiebe-Rücknahme sicher möglich ist (wie im Kontextmenü); auch die Pfeile
  merken sich ihre letzte Verschiebung. Die Knöpfe zeigen denselben Zustand wie
  die Originale, sind übersetzt, und die Ansicht wird nach jeder Aktion neu
  aufgebaut.

  aufgebaut.
- **„Weitere Befehle“ nur noch so groß wie sein Inhalt:** Die Startansicht ist
  780×201 statt 820×560 (riesige leere Fläche); die Gruppen „Die Karte“,
  „Reihenfolge“, „Lautstärke“ sind 520×308 / 520×277 / 520×184.
- **„Die Karte“ ist aus „Weitere Befehle“ heraus:** Die Kartenbefehle stehen im
  „Wellenform & Tempo“-Fenster; im Patch-Menü bleiben nur Reihenfolge und Lautstärke.
- **Knopflogik der neuen Fenster nachgezogen:** Der sichtbare „Lautstärke …“-Knopf
  im Hauptfenster folgt jetzt der Auswahl (die Referenz zeigte auf den alten Knopf).
  Gleichnamige Doppelknöpfe in beiden Fenstern werden auf denselben Zustand
  gebracht (Anhören, Änderungen anwenden, Tempo messen, Lautstärke).
## 3.145.257 — 2026-12-24

- **Darstellung auf 1280×800 repariert:** Auf niedrigen Bildschirmen fallen die
  dekorative Überschrift und die letzte Kurzbefehl-Zeile weg, die Abstände sind
  enger. Damit bleiben „Anhören“ und die Zeile Stopp / Wellenform & Tempo /
  Weitere Befehle / Lautstärke vollständig sichtbar (Ubuntu maximiert 1280×729).
- **„Wellenform & Tempo“ paßt auf den Schirm:** Das Fenster war fest 1200×900
  und lag auf 1280×800 unten außerhalb. Es richtet sich jetzt nach der
  Bildschirmgröße (1280×720) — „Fertig“ ist erreichbar.
- **Sicherung beim Start:** Prüft vorher den freien Platz, fängt Kopierfehler ab
  und räumt einen unvollständigen Sicherungsordner wieder auf.
- **Karte während der Benutzung entfernt:** Die Patchliste wirft keine
  Fehlerlawine mehr (WinError 87), sondern bleibt leer, bis die Karte wieder da ist.
- **Neue Pflichtprüfung:** Für jede Veröffentlichung müssen Sichtbelege von
  macOS, Windows und Ubuntu vorliegen (mindestens 1280×800).

## 3.145.256 — 2026-12-24

- **Schmale Fenster (z. B. Mac mini) bleiben lesbar:** Bei mittlerer Breite zeigt die
  Liste Platz, Name, Dauer, Tempo und Rhythmus; bei sehr schmaler Breite nur Platz,
  Name und Dauer — statt alle sieben Spalten zu zerquetschen. Die rechte Spalte
  bleibt vollständig.
- **Niedrige Bildschirme (1280×800, 1024×768):** Die lange zweite Fußzeile fällt
  weg (auf 768 beide), damit die Knopfreihe (Stopp, Wellenform & Tempo …,
  Weitere Befehle, Lautstärke …) nicht zusammengeschoben oder abgeschnitten wird.

## 3.145.255 — 2026-12-23

- **Aufgeräumt:** „Klang: hoch/tief“ steht jetzt beim Metronom im Hauptfenster;
  „Änderungen am markierten Patch anwenden …“ direkt über „Anhören“.
  „Bearbeiten …“ heißt jetzt „Wellenform & Tempo …“.
- **„Weitere Befehle“ statt Knopfwand:** drei Bereiche — Die Karte,
  Reihenfolge, Lautstärke — führen zu ihren 2–6 Befehlen; „← Zurück“ und
  „Fertig“.
- **Behoben:** Das Auswahlmenü lief rechts aus dem Fenster („Klang“
  unvollständig sichtbar); es rückt jetzt ganz ins Fenster. „Wellenform &
  Tempo“ und „Weitere Befehle“ bleiben zuverlässig vorn; doppelte
  Auswahlfelder sind entfernt.
- Die frühere Fassung 3.145.254 wurde zurückgezogen.

## 3.145.254 — 2026-12-23

- **Korrektur zu 3.145.253:** „Bearbeiten …“ holt sein Fenster jetzt zuverlässig
  nach vorn (Tochterfenster des Hauptfensters, kurz obenauf). Es verschwindet
  nicht mehr nach einem Flackern.
- Die doppelten Auswahlfelder (Ende, Rhythmus, Wiedergabe) und das doppelte
  „Klick hörbar“-Kästchen im verborgenen Bearbeiten-Fenster sind entfernt:
  die sichtbaren Felder im Hauptfenster lassen sich wieder auswählen.

## 3.145.253 — 2026-12-23

- **Neues Hauptfenster mit großer Patchliste.** Links die ganze Liste (alle
  zwölf Plätze, zweizeilig mit Name und Werten), rechts die Detailspalte des
  gewählten Patches: Ende/Rhythmus/Wiedergabe, Tempo mit „messen“,
  „Danach“ mit automatisch weiter und Ziel, Metronom, „Anhören“ sowie
  „Bearbeiten …“.
- **Alles bleibt erreichbar:** Wellenform, Zoom, Springen, Blättern,
  Tempo/Metronom, Lautstärke und die Knopfreihen liegen im neuen
  „Bearbeiten“-Fenster (mit „Fertig“ zurück zur Liste).
- **Tempo messen:** ehrlicher Wartetext („Das Fenster reagiert so lange
  nicht“) und obenliegendes Wartefenster; nach der Messung erscheint
  „Gemessen — noch nicht gespeichert.“ mit „Tempo speichern“ und „Zurück
  auf den alten Wert“. Die Taktart bleibt ein Vorschlag zum Übernehmen.
- Fensterbreite für die zweispaltige Ansicht: 1500 pt.

## 3.145.252 — 2026-12-23

- **Fenstertest: der seltene Fehler „Eject drive“ ist behoben.** Die
  Return/Escape-Bindungen des Ja/Nein-Dialogs nehmen jetzt auch einen Aufruf
  ohne Event-Objekt an (Standardwert). Vorher konnte ein Tastenevent im
  Fenstertest einen `TypeError` auslösen und die Prüfung rot machen.
  Sonst keine Änderung gegenüber 3.145.251.

## 3.145.251 — 2026-12-23

- **„Ganz ans Ende“ findet auch bei Patch200 einen Platz.** Lag der letzte
  Patch auf Platz 200 (etwa Patch01–25 und Patch200), rechnete die
  Voreinstellung höchste Nummer + 1 = 201 und brach mit „Platz 200 ist
  belegt“ ab, obwohl weiter vorn Plätze frei waren. Jetzt nimmt sie die
  erste freie Lücke und sagt es in der Fortschrittsanzeige. Ist der
  Speicher wirklich voll, bleibt die Fehlermeldung.

## 3.145.250 — 2026-12-23

- **Tk-Fehler blockieren die Oberfläche nicht mehr.** Ein Fehler aus einem
  Tk-Rückruf wird jetzt nur noch in `jamman-fehler.log` geschrieben; das
  zusätzliche Meldungsfenster entfällt. Es konnte die Oberfläche und die
  automatischen Tests anhalten. Sonst keine Änderung gegenüber 3.145.249.

## 3.145.249 — 2026-12-23

- **„Datei aufs Pedal“: Umwandlung nur noch, wenn sie nötig ist.**
  Ein vertauschter Formatvergleich (Kanäle und Bit gegeneinander) ließ jede
  WAV als unpassend gelten. Eine schon passende 44,1-kHz-/16-Bit-Datei wird
  jetzt direkt kopiert; nur bei wirklicher Abweichung wird umgewandelt.
- **Die Lautstärke-Rückfrage kommt zuverlässig nach vorn.** Auf Linux konnte
  „Lautstärke der neuen Datei“ hinter dem Hauptfenster stehen. Jetzt wird
  das Fenster erst sichtbar gemacht, dann in den Vordergrund geholt und
  danach noch einmal gehoben. Weiter mit „Diesen Patch ändern“.
- **Tk-Fehler stehen jetzt in `jamman-fehler.log`.** Fehler aus
  Tk-Rückrufen wurden bisher nur auf die Konsole geschrieben; darum blieb
  das Protokoll leer, wenn ein Klick still scheiterte. Jetzt werden sie dort
  festgehalten (ohne Dialog, damit ein Rückruf nicht blockiert).
- **Neue Regressionstests** für den Formatvergleich und den echten
  Kartenleser-Weg („Karte im Laufwerk“ → „Aufspielen“ → „Diesen Patch ändern“).

## 3.145.248 — 2026-12-23

- **USB-Aufspielen: wieder das richtige Audioformat.**
  Seit der Mono-Unterstützung konnte der USB-Weg ohne geladene Karte für
  Solo XT, Solo HD und Stereo fälschlich Mono-Dateien schreiben; diese
  Patches erschienen in der Liste, spielten aber nicht. Umgekehrt konnte
  nach einer geladenen Stereo-Karte der JamMan Solo Stereo bekommen. Jetzt
  bestimmt der tatsächlich gewählte Speicherpfad das Format: Solo = Mono,
  Solo XT / Solo HD / Stereo = Stereo.
- **Stille Datei löscht den alten Patch nicht mehr.**
  Der atomare Schreibweg entfernt bei „nur Stille“ nur noch die neue
  Fassung im Temp-Ordner; der bisherige Patch an diesem Platz bleibt.
- **Snap unter Ubuntu: ffmpeg läuft wieder.**
  Das Snap-Paket findet die PulseAudio-, BLAS- und LAPACK-Bibliotheken;
  damit funktionieren Umwandeln und MP3-Lesen auch dort.

## 3.145.247 — 2026-12-22

- **Patchliste drucken.** Neben der Gesamtlaufzeit steht jetzt »Liste drucken …«.
  Es öffnet eine Druckvorschau auf A4 quer mit allen Spalten der Liste
  (Platz, Name, Dauer, Ende, Wiedergabe, Tempo, Rhythmus), Seitenzahl und
  Gesamt. Gedruckt wird die aktuelle Liste — auch Suchtreffer.
- **Sortierung wählbar.** In der Druckvorschau steht ein Auswahlfeld
  (Platz, Name, Dauer), vorbelegt mit der Sortierung des Hauptfensters.
  Umstellen sortiert nur die Vorschau und den Druck neu.
- **Druck über den Systemdruckdialog** (dort auch als PDF speicherbar), je
  12 Zeilen ein Blatt mit wiederholter Kopfzeile.
- **Selbsttest prüft die Druckvorschau.**

3.145.246 wurde zurückgezogen und durch diese Fassung ersetzt.

## 3.145.246 — 2026-12-22

- **Gesamtlaufzeit auf einen Blick.** Unter dem Pfad zeigt das Hauptfenster die
  Gesamtlaufzeit aller geladenen Patches, z. B. „12 Patches · zusammen 40:47
  Minuten“. Das gilt für die SD-Karte wie für den internen Speicher. Nach
  Löschen, Aufspielen, Kürzen, Teilen und anderen Änderungen wird die Zahl
  sofort neu berechnet.
- **Klarer Hinweis zur Kopie.** Wurde am Pedal etwas geändert, sagt der Hinweis,
  wie der neue Stand ins Hauptfenster kommt: „Pedal über USB“ →
  „Ganze Kopie ins Hauptfenster holen …“.
- **Selbsttest prüft die neue Zeile.**

## 3.145.245 — 2026-12-22

- **Gleiche Fenstergröße in allen acht Sprachen.** Das Hauptfenster war bisher
  auf Spanisch breiter als in den übrigen Sprachen; jetzt gilt für alle
  dieselbe aus dem größten gemessenen Bedarf bestimmte Mindestgröße. Bei
  kleinen Bildschirmen schrumpfen weiterhin alle gemeinsam.
- **Sicherungsplatte wird auch nach dem Start erkannt.** Fehlte die Platte beim
  Öffnen, blieb die App bis zum Neustart beim lokalen Ersatz
  `JamMan-Sicherung-lokal`. Jeder Sicherungszugriff bestimmt den Ort jetzt neu
  über den Alias.
- **Automatisches Nachziehen verliert keine Sicherungen mehr.** Der Helfer führt
  lokale Sicherungen additiv mit dem Ziel zusammen, statt vorhandene gleichnamige
  Ordner zu ersetzen. Dazu wurde der Hintergrunddienst auf den Python mit
  Schreibrecht umgestellt.
- **Fehlerwächter wieder vollständig.** Die geprüfte Vergleichsbasis wurde nach
  Sichtung aller 436 stillen Aufräumpfade fortgeschrieben; irreführende
  Fehlermeldungen bleiben verboten.

## 3.145.244 — 2026-12-22

- **Selbsttest-Meldung vollständig.** Die 120-Zeichen-Grenze ist entfernt; die
  Fehlermeldung beim fehlenden Sicherungsziel wird in allen acht Sprachen bis
  zum Satzende angezeigt. 3.145.242 war deshalb zurückgezogen worden.
- **Selbsttest vollständig übersetzt.** Audio-Prüfungen, Testkarten-Zeile,
  Ergebnis, Hinweise und Bedienangaben laufen jetzt durch die Übersetzung.
  Auch weitere Ausgaben in der App (u. a. Bestandsliste, Sicherungs-Aufräumen,
  Kommandozeile) und das „Zoom“-Label sind in allen acht Sprachen übersetzt.
- **Textprüfung erweitert.** Sie findet forthin auch Texte in
  Ausgabehelfern wie `sag(...)`, in zusammengesetzten Ausdrücken und vor dem
  Formatieren angewendete `T()`-Aufrufe. Der Funktionstest prüft angezeigte
  Texte gegen den Katalog und meldet deutsche Reste.

## 3.145.243 — 2026-12-22 (nicht veröffentlicht)

Diese Fassung wurde nicht ausgeliefert (Testfehler in der CI); der Tag bleibt.

## 3.145.242 — 2026-12-21 (zurückgezogen)

- **Selbsttest-Zeile klarer.** Im Funktionstest stand bei der absichtlichen
  Ablehnung eines fehlenden Sicherungsziels „Befehl sichern meldet: Fehler:
  … ist kein Ordner …“. Das las sich wie ein Fehler, obwohl der Befehl richtig
  abgelehnt hat. Jetzt heißt es „Befehl sichern lehnt fehlendes Ziel ab: …“,
  und die Kürzung lässt den Pfad besser erkennen.

## 3.145.241 — 2026-12-21

- **Testkorrektur.** Der neue Regressionstest für das schmale Fenster wird auf
  Systemen ohne Tk (Debian-Paketbau) übersprungen; die Spaltenprüfung läuft
  weiter. Die Änderungen aus 3.145.240 sind unverändert enthalten.

## 3.145.240 — 2026-12-21

- **Schmales Fenster: alles bleibt lesbar.** Beim Zusammenschieben auf
  1000 pt wurden in der Liste der Tempo-Kopf samt Werten und darunter
  „automatisch weiter“ abgeschnitten. Die Spalten werden jetzt bei
  Platzmangel verkleinert (nie unter die Kopfzeile), und die drei Kästchen
  stehen in einer eigenen Zeile unter der Zeitangabe.

## 3.145.239 — 2026-12-21

- **Selbsttest prüft das Fenster auch bei geöffnetem Programm.** Wer den
  Selbsttest im laufenden Fenster startete, sah bisher nur den Hinweis
  „Kein Fenster geprüft“. Der Testprozess kam an der Ein-Instanz-Sperre des
  Hauptfensters nicht vorbei. Jetzt baut er sein Testfenster trotzdem und
  prüft es in allen acht Sprachen.

## 3.145.238 — 2026-12-21

- **ffmpeg-Anleitung in allen acht Sprachen.** Die Anleitung im Fenster (MP3/M4A)
  war bisher nur deutsch; jetzt gibt es sie auch auf Englisch, Französisch,
  Spanisch, Italienisch, Portugiesisch, Japanisch und Chinesisch — einschließlich
  der Windows-Wege.
- **Sprachliche Feinarbeiten.** Im Deutschen heißt es „das Selbst-Update“; im
  Englischen sind die Anführungszeichen korrigiert; im Französischen heißt es
  „le firmware“ und die Auslassungspunkte haben geschützte Leerzeichen; im
  Spanischen und Portugiesischen stimmen Anführungszeichen und Abstände; im
  brasilianischen Portugiesisch wurde „ficheiro“ zu „arquivo“.
- **Dialoge bei Platzmangel.** Der Vorgabe-Knopf im Aufräum-Dialog wird auf
  Französisch und Spanisch nicht mehr abgeschnitten; im französischen und
  italienischen Pegelprotokoll-Dialog heißen die beiden Knöpfe nicht mehr gleich
  („Rétablir“ / „Ripristina“).
- **Dezimalkomma und Spaltenkopf.** Aus „12.5 Minuten“ wird im Deutschen
  „12,5 Minuten“; die spanische Spaltenüberschrift „Reproducción“ ist
  vollständig lesbar.

## 3.145.237 — 2026-12-20

- **Japanisch in den Menüs weiter bereinigt.** „Setlist“ stand in mehreren
  japanischen Menübeschriftungen englisch, obwohl das Glossar
  „セットリスト“ verlangt. Die drei Stellen sind korrigiert; der
  Glossarprüfer kennt diese Variante jetzt mit (Dateiname `Setlist.txt`
  bleibt unverändert).
- **Sprachmatrix angelegt:** 37 Menübeschriftungen × 8 Sprachen geprüft,
  alle vorhanden; LanguageTool-Hinweise gesichtet.

## 3.145.236 — 2026-12-20

- **Japanische Begriffe vereinheitlicht.** Die neue Übertragungsfunktion
  schrieb an mehreren Stellen „パッチ“ und „プレイス“, während das
  Projekt-Glossar dort „Patch“ und „スロット“ vorsieht. Der japanische
  Katalog ist bereinigt; auch „音色“ an Patch-Stellen wurde zu „Patch“,
  und der Knopf heißt jetzt „… にコピー“ statt „… へコピー“.
- **Glossarprüfung erweitert.** Der Prüfer erkennt die bisher übersehenen
  Varianten プレイス und 音色 künftig mit. Außerdem sind drei chinesische
  und drei italienische Glossarabwerichungen mitkorrigiert.

## 3.145.235 — 2026-12-20

- **Der Kopierknopf im Übertragungsdialog ist wieder vollständig lesbar.**
  Nach dem Wechsel von „Kopieren“ auf „Verschieben“ und in der
  Kopieranzeige war die Beschriftung angeschnitten („Patch35 kopier“).
  Der Knopf nimmt jetzt seine Breite aus der längsten Beschriftung
  („Auf Patch200 verschieben“) und bleibt auch bei dreistelligen
  Platznummern vollständig.

## 3.145.234 — 2026-12-20

- **SD-Karte im Kartenleser wird jetzt berücksichtigt.** Wer die Karte im
  Rechner hat und im USB-Fenster bei „Interner Speicher“ einen Patch über
  „Auf die SD-Karte übertragen …“ kopiert oder verschiebt, bekam bisher
  „Im Pedal steckt keine Karte.“ Jetzt erkennt das Werkzeug die im
  Hauptfenster geladene SD-Karte im Kartenleser und schreibt dorthin.
  Findet es weder im Pedal noch im Rechner eine Karte, nennt der Hinweis
  beide Möglichkeiten.

## 3.145.233 — 2026-12-20

- **Patch direkt in den anderen Speicher übertragen.** Im USB-Fenster
  öffnet ein Rechtsklick auf einen Patch „Auf die SD-Karte übertragen …“
  (bzw. „In den internen Speicher übertragen …“). Der Dialog zeigt freie
  und belegte Zielplätze; ein belegter Platz ist gesperrt. Der eine
  Hauptknopf heißt „Auf PatchNN kopieren“ oder „Auf PatchNN verschieben“.
  Beim Verschieben wird das Original erst nach erfolgreicher Prüfung der
  Kopie gelöscht. Ein Fortschrittsbalken begleitet die Übertragung; bei
  einem Fehler wird der angefangene Zielplatz wieder entfernt.
- **Ohne Karte keine irreführenden Schaltflächen.** Auswahlabhängige
  Knöpfe (u. a. Umbenennen, Löschen, Lautstärke) sind ohne geladene Karte
  jetzt gesperrt, auch nach dem Verlust einer zuvor geladenen Karte.
- **Klarere Texte.** Der Lautstärkedialog beim Aufspielen spricht von der
  neuen Datei statt von einem vorhandenen Patch. In der Hinweiszeile bei
  „Änderungen am markierten Patch anwenden …“ sind die Anführungszeichen
  vollständig.

## 3.145.232 — 2026-12-20

- **Lautstärke klar getrennt: nur markierter Patch oder ganze Karte.** Im
  Hauptfenster stehen jetzt „Nur markierter Patch: Lautstärke …“ und
  „Ganze Karte: Alle Patches gleich laut machen …“. Der neue Dialog
  „Lautstärke …“ kann auf gleiche Lautstärke bringen (lauteste Stelle
  auf -1 dB) oder um eine Zahl in dB lauter/leiser machen. Er sagt, dass
  nur dieser Patch geändert und vorher gesichert wird.
- **Lautstärke im Rechtsklickmenü.** Der Eintrag „Lautstärke …“ ändert
  genau den angeklickten Patch.
- **„Änderungen am markierten Patch anwenden …“** (früher „Einstellungen
  anwenden“) schreibt Ende, Rhythmus, Wiedergabe und Ausblenden. Die
  Rücknahme heißt jetzt „Lautstärke-Änderung zurücknehmen …“.
- **„Alle Patches gleich laut machen …“ meldet das Ergebnis:** wie viele
  Patches geändert wurden und wie viele schon passend waren.
- **Nahtlos abspielen beim Teilen.** Der Teilen-Dialog erklärt jetzt den
  Übergang: Die Teile werden ohne Tonverlust getrennt; im Werkzeug laufen
  sie mit „automatisch weiter“ oder „Als nächstes“ lückenlos. Mit
  „Nach dem Teilen im Werkzeug nahtlos abspielen“ startet das erste
  Teilstück von selbst. Am Pedal mit dem FS3X den nächsten Loop mindestens
  2 Sekunden vor dem Ende vormerken; ohne FS3X entsteht mit UP/DOWN eine
  kurze Pause. Fade 0 ms = nahtlos.
- **Aufspielen fragt die Lautstärke im selben Dialog.** Die bisherigen
  dB-Felder im Hauptfenster entfallen; die Option „Nicht ändern
  (Originallautstärke)“ lässt eine neue Datei unverändert. Die Verstärkung
  wird weiterhin bei 0 dB begrenzt.

## 3.145.231 — 2026-12-20

- **Vormerkungsanzeige wird beim Start zurückgesetzt.** Wer einen Patch
  vorgemerkt hatte und die Wiedergabe neu startete, sah am Knopf weiter
  „vorgemerkt N“, obwohl die Vormerkung bereits in die laufende Wiedergabe
  übernommen war. Jetzt heißt der Knopf wieder „Als nächstes“. Die
  Wiedergabe selbst war nicht betroffen.

**3.145.230 wurde zurückgezogen** und durch 3.145.231 ersetzt.

## 3.145.230 — 2026-12-20

- **Vorgemerkt bleibt beim Vorspulen.** Wer einen Patch abspielt, mit
  „Als nächstes“ den nächsten vormerkt und dann in der Wellenform oder mit
  den Sprungknöpfen vorspult, hört am Ende des Sprungziels den vorgemerkten
  Patch. Vorher wurde die Vormerkung durch die kurze Sprungpause schon
  mitten im Sprung verbraucht.

## 3.145.229 — 2026-12-20

- **Dateidialog: sortieren und Audioformate filtern.** Die Trefferliste
  zeigt jetzt Name, Datum und Größe. Über „Sortierung“ lässt sich nach
  Name, Datum oder Größe jeweils auf- oder absteigend ordnen. Das
  Formatfeld beschränkt die Liste auf eine der unterstützten
  Audioendungen (WAV, MP3, FLAC, …) oder lässt alle zu. Sortierung und
  Formatfilter gelten auch für die rekursive Suche.

## 3.145.228 — 2026-12-19

- **Teilen lässt die Pause stehen.** „An Pausen schneiden“ sucht weiterhin
  die ruhige Stelle für die Naht, entfernt die Pause aber nicht mehr.
  Geschnitten wird an ihrem Ende; die Teile ergeben aneinandergereiht
  samplegenau wieder die ganze Aufnahme. Der frühere Wortlaut „Die Pause
  wird weggelassen“ und der alte Standard sind korrigiert. Auf der
  Kommandozeile holt `--ohne-pause` das frühere Entfernen zurück;
  `--mit-pause` bleibt für ältere Aufrufe gültig.
- **Platz löschen direkt im USB-Fenster.** Der Weg steht jetzt oben im Menü
  **Schreiben → Platz löschen …** statt unter Fachwerkzeuge und außerdem im
  Rechtsklickmenü der Patchliste. Ist genau ein Patch markiert, gilt dieser
  Platz. Sicherungsangebot und Bestätigung bleiben unverändert.

**3.145.227 wurde zurückgezogen:** Die Fassung entfernte beim Teilen an
Pausen die Pause und verbarg das Löschen im USB-Fenster zu tief.
3.145.228 ersetzt sie. Der Tag und die Einträge zur Geschichte bleiben.

## 3.145.227 — 2026-12-19

- **Teilen jetzt auch über USB.** Wer „Datei aufs Pedal“ ohne geladene
  Speicherkarte benutzt und eine Datei über 10 Minuten wählt, bekommt jetzt
  sofort „Teilen“, „Auf 9:59 kürzen“ und „Abbrechen“ angeboten. „Teilen“
  öffnet den Teilen-Dialog für genau diese Datei; die Teile landen auf den
  nächsten freien Plätzen des gewählten Speichers. Auch der Knopf „Audio aufs
  Pedal“ im USB-Fenster nimmt diesen Weg.
- **Der separate Knopf „Datei teilen“ entfällt.** Das Angebot steckt jetzt in
  beiden Wegen von „Datei aufs Pedal“ (Speicherkarte und USB). Die Anleitung
  und die Werkzeugseiten beschreiben dafür den neuen Weg.

## 3.145.226 — 2026-12-19

- **Fortschrittsdialog bleibt nicht mehr stehen.** Nach dem Anlegen einer
  Sicherung über 30 MB blieb „Sicherung anlegen“ bei „einen Moment …“ stehen,
  obwohl die Datei fertig kopiert war. Der Tk-Takt des Balkens und das
  blockierende `update()` hielten sich gegenseitig fest. Jetzt wird nur die
  Anzeige aufgefrischt; Speichern, Löschen und andere lange Vorgänge laufen
  wieder zu Ende.
- **Die Dateisuche findet auch Ordnernamen.** Ein Suchbegriff wie
  „Jamman-Sets 26“ filtert jetzt die Ordnerliste und findet die Audiodateien
  in diesem Ordner. Der vollständige Pfad der Treffer wird beim Suchen
  berücksichtigt.
- **Teilen direkt aus „Datei aufs Pedal“.** Bei einer Aufnahme über 10 Minuten
  stehen dort jetzt „Teilen“, „Auf 9:59 kürzen“ und „Abbrechen“ zur Wahl.
  „Teilen“ öffnet sofort das Teilen-Fenster für dieselbe Datei. Die Zahl der
  Teile wird passend vorgeschlagen: über 20 Minuten drei, über 30 Minuten vier,
  über 40 Minuten fünf usw. (bei 51:10 Minuten also sechs).
- **Teilen-Fenster erklärt seine Felder.** „Schwelle %“ und „Pause s“ werden
  beschrieben. Ohne „an Pausen schneiden“ sind beide Felder gesperrt und werden
  nicht geprüft; mit Häkchen steht dabei, dass die Pause an der Naht
  weggelassen wird und der nächste Teil danach beginnt.

## 3.145.225 — 2026-12-17

- **Tk-Rückruf abgesichert.** In den beiden Eingabefeldern des Teilen-Fensters
  und der Sprach-/Auswahlauswahl kann ein <Configure>-Rückruf ohne Ereignis
  laufen. Er nimmt ein fehlendes Ereignis jetzt an (`e=None`), wie zuvor schon
  beim RunderKnopf. Das verhindert einen sporadischen Fehler beim Öffnen von
  „Datei teilen“ unter Linux/X11.

## 3.145.224 — 2026-12-17

- **Die Hilfe ist auf dem neuesten Stand.** Die Anleitung im Werkzeug nennt die
  bestätigten Stände für Solo XT, Stereo, Delay und den originalen JamMan Solo;
  beim Solo HD stehen die zwei untersuchten Geräte und der Thomann-Bestand, der
  Gerätestand bleibt offen. Die drei freigegebenen Nutzerstimmen stehen in
  „Was Nutzer sagen“; der Abschnitt zum Teilen langer Aufnahmen heißt jetzt
  „Der 10-Minuten-Trick“.
- Das Programm selbst ist unverändert.

## 3.145.223 — 2026-12-16

- **Windows: Das Setup bringt Python jetzt mit.** Bisher setzte es Python 3 mit
  tkinter und pyserial auf dem Rechner voraus; fehlte etwas, zeigte der Installer
  einen Dialog. Jetzt enthält das Setup eine eigene Python-Hülle; das Werkzeug
  läuft auch auf Windows-Rechnern ohne installiertes Python. Die ZIP und die
  Kommandozeile brauchen weiterhin Python.
- **Stiller Lauf (auch für Winget):** Der Installer läuft ohne Rückfrage durch; der
  Python-Dialog ist entfernt. Die Verknüpfungen zeigen auf die neue Hülle.
- Die Bedienung ist unverändert; die anderen Systeme bekommen die Fassung nur der
  Einheitlichkeit halber.

## 3.145.222 — 2026-12-15

- **Wiedergabe (loop/single) direkt im USB-Fenster ändern.** Im Fenster
  »Pedal über USB« steht unter der Patchliste jetzt ein Kasten für den
  gewählten Patch: **Wiederholen (loop)** oder **Einmal (single)** wählen und
  mit **In den Patch schreiben** übernehmen. Geändert wird nur diese eine
  Einstellung; Name, Ende, Tempo und alles Weitere bleiben wie gehabt im
  Hauptfenster. Vorher wird die Einstellung gesichert; der letzte
  Schreibvorgang läßt sich mit »Letzten Schreibvorgang zurückholen« wieder
  einspielen. Der Selbsttest prüft, daß nur `IsLoop` geändert wird und
  `IsReversed` unverändert bleibt.

## 3.145.221 — 2026-12-15

- **Die Umwandlung klappt jetzt auch ohne ffmpeg.** Der Ersatzweg der Umwandlung
  (reines Python, ohne afconvert und ffmpeg) benutzte ein Modul, das in neueren
  Python-Fassungen fehlt. Auf Linux ohne ffmpeg schlug das Umrechnen einer
  WAV-Datei deshalb fehl. Stereo zu Mono, Mono zu Stereo und mehr als zwei
  Kanäle werden jetzt in reinem Python umgerechnet.

## 3.145.220 — 2026-12-15

- **JamMan Solo: Die Karte wird jetzt auch beschrieben.** Der Solo speichert und
  spielt seine Loops mono (44,1 kHz, 16 Bit, 1 Kanal). Der Card Tool hat sie bisher
  auf Stereo gebracht — die Dateien erschienen auf dem Pedal, wurden aber nicht
  abgespielt. Der Solo-Schreibweg in Karte und USB arbeitet jetzt mono; Stereo,
  Solo XT und HD bleiben stereo. Stereo-Dateien, die schon auf der Solo-Karte
  liegen, müssen durch Mono-Dateien ersetzt werden.

- **Die Wellenform spielt nach dem Loslassen weiter.** Nach dem Ziehen oder
  Klicken der Position in einem Loop läuft die Wiedergabe jetzt von dort weiter.

## 3.145.219 — 2026-12-14

- **Die Kurzbefehle stehen auf jedem Bildschirm vollständig.** Bisher zeigte
  ein knapper Bildschirm (unter 1050 Punkten Höhe) nur eine kurze Zeile; jetzt
  stehen überall dieselben zwei Zeilen — auf knappen Bildschirmen eine Stufe
  kleiner, damit die Patch-Liste ihre drei Zeilen behält. Unten bleibt Luft,
  damit der maximierte Windows-Rahmen nichts anschneidet.

## 3.145.218 — 2026-12-14

- **Die Zahl am Ende des Aufnahme-Fortschritts springt nicht mehr.** Die
  Abschlußmeldung nennt jetzt die Dateigröße (»62 MB«) wie die laufende
  Meldung (»7 von 62 MB«) — nicht mehr die Summe aller bisher geholten
  Aufnahmen.

## 3.145.217 — 2026-12-14

- **Die Kopie sagt jetzt, was wirklich fehlt.** Fehlt in einer Kopie eine
  Aufnahme, stand dort »das Pedal zeigt solche Plätze nicht an« — falsch: das
  Pedal hat sie. Jetzt steht »2 Plätze ohne Aufnahme: Patch14, Patch20 — im
  Pedal vorhanden«, und die Frage bietet »Jetzt ergänzen« an.

## 3.145.216 — 2026-12-14

- **Der Aufnahme-Fortschritt springt nicht mehr.** Jede Meldung nennt den
  Patch-Namen; die Größe steht in ganzen MB (»7 von 62 MB«) statt mit
  Nachkommastelle.
- **Das Fenster bleibt nach dem Import vollständig.** Nach dem Öffnen oder
  Auffrischen der Kopie wird die Größe neu angepasst — der untere Bereich
  (Lautstärke) wird nicht mehr abgeschnitten.

## 3.145.215 — 2026-12-14

- **»Platz ist leer« heißt jetzt, was wirklich fehlt.** Hat eine Kopie die
  Beschreibung, aber keine Aufnahme, fragt das Werkzeug: »Die Aufnahme fehlt in
  dieser Kopie. Jetzt vom Pedal holen?« — statt eines leeren Platzes.
- **»Später« wird nicht vergessen.** Wer beim Kopieren »Später« wählt, sieht den
  Zustand (»Kopie unvollständig — Aufnahmen fehlen«), und die Frage kommt beim
  nächsten Öffnen wieder.
- **Nach dem Schreiben ins Pedal** bietet das Werkzeug an, den Patch auch in der
  Kopie auf dem Rechner zu ersetzen.

## 3.145.214 — 2026-12-14

- **USB: kein leerer Platz mehr.** Beim Schreiben ins Pedal wird der alte Platz
  nicht mehr vorher gelöscht; die neuen Dateien überschreiben ihn. Bricht etwas
  ab, wird die Sicherung automatisch zurückgeschrieben.
- **Die Sicherung zeigt Fortschritt:** »Sichere den alten Platz … 12,3 / 45,6 MB«
  sofort, statt nur eines Textes ohne Bewegung.
- **Namenstreffer als Teilwort:** »DaDaDa« schlägt »DaDaDa-Lang« (Patch50) schon
  beim ersten Versuch vor.

## 3.145.213 — 2026-12-14

- **Überschreiben ist jetzt sicher.** Der neue Patch entsteht in einem
  Temp-Ordner; der alte Platz bleibt stehen, bis der neue vollständig ist.
  Schlägt etwas fehl, bleibt der alte Patch unversehrt (Sicherung zusätzlich).
- **Kein leerer Platz mehr beim Überschreiben.** Die Vorlage (phrase.xml,
  patch.xml) wird gelesen, bevor der alte Platz weicht.
- **Der Balken zeigt die Schritte:** »Sichere den alten Platz … Patch50«,
  »Wandle und schreibe …«, dann fertig.

## 3.145.212 — 2026-12-14

- **Keine unsinnige Platz-Vorgabe mehr.** Das Feld »Auf einen bestimmten Platz«
  zeigte immer den ersten freien Platz (auf dieser Karte 21), obwohl »Ganz ans
  Ende« gewählt war. Jetzt bleibt es leer, bis man den Platz selbst wählt.
- **Der Dateiname trifft einen Patch-Namen:** Beim Aufspielen von
  »DaDaDa-Lang.wav« wird Patch50 »DaDaDa-Lang« vorgeschlagen (mit Sicherung,
  falls der Platz belegt ist). Sonst bleibt es bei »Ganz ans Ende«.

## 3.145.211 — 2026-12-14

- **Suche im Datei-Dialog.** Beim Tippen verkleinert sich die Dateiliste des offenen
  Ordners sofort. Der Knopf »Suchen« durchsucht zusätzlich alle Unterordner nach
  Dateinamen (Fortschritt, Stop, höchstens 500 Treffer); Doppelklick öffnet einen
  Treffer direkt. Gesucht wird im Namen, nicht im Inhalt.

## 3.145.210 — 2026-12-14

- **Die Zeile unten bleibt stehen.** Status und Kurzbefehle werden jetzt als
  unterer Streifen zuerst gepackt; eine zu kleine Fensterhöhe schneidet sie
  nicht mehr ab — die Liste wird stattdessen kürzer.
- **Leerer Platz: Audiodatei holen.** »Patch19 ist leer. Jetzt eine Audiodatei
  auf diesen Platz legen?« öffnet den bekannten Weg »Datei aufs Pedal« mit
  Patch19 vorausgewählt.

## 3.145.209 — 2026-12-14

- **»Alle angleichen« zeigt sofort seinen Fortschritt.** Bisher lief die Meßphase
  (jede WAV wird gelesen) unsichtbar, bevor der Balken erschien — der Rechner zeigte
  nur den Beachball. Jetzt erscheint das Fenster sofort und meldet »messe 3/21: …«;
  auch die Sicherung läuft im selben Fenster. Auf dem Mac rechnet dabei eine
  C-Funktion (audioop); ohne sie bleibt der bisherige Weg.
- **Die Hilfezeilen unten werden nicht mehr abgeschnitten.** Reicht die Fensterhöhe
  nicht, entfällt die Legende (»loop = …«), statt halb unter dem Rand zu stehen.
- **Klarer Satz bei einem leeren Platz:** »Patch19 ist leer (keine Aufnahme).
  Bitte einen anderen Patch wählen.« statt »Patch hat keine WAV«.

## 3.145.208 — 2026-12-13

- **Klick und Ton kommen jetzt aus einer Datei.** Der Metronom-Klick lief bisher in
  einem zweiten Abspielprozeß und setzte dadurch einige Millisekunden vor oder hinter
  dem Ton ein. Jetzt werden beide vor dem Start gemischt und zusammen abgespielt —
  der Klick sitzt auf dem Ton. Fehlt ffmpeg, bleibt der bisherige Weg; auf Windows
  ohne ffplay bleibt der Klick dann aus, die Musik läuft weiter.
- **Klick an/aus und die Klick-Lautstärke wirken während der Wiedergabe** — die
  Wiedergabe setzt dafür kurz an derselben Stelle aus.
- **Nach der Installation die App beenden und neu starten.** Eine laufende Instanz
  behält den alten Code im Speicher.

## 3.145.207 — 2026-12-13

- **Auswahlfelder bleiben vollständig:** Der erste Eintrag eines Menüs verschwand, sobald er
  der aktuelle Wert war — beim Klang, bei der Sortierung und bei den Aufspiel-Dialogen
  (Ende, Rhythmus, Wiedergabe). Jetzt bleibt jede Möglichkeit wählbar.
- **Die Klangwahl des Metronoms bleibt erhalten:** einmal gewählt, steht sie beim nächsten
  Start noch so.

## 3.145.206 — 2026-12-13

- **JamMan Solo erkannt:** Die Karte des JamMan Solo (Ordner `xml`) wird gelesen; geschrieben
  wird dort noch nichts, bis das Gerät bestätigt ist.
- **Taktart-Hinweis nicht mehr abgeschnitten:** »Taktart N übernehmen (unsicher)« paßt jetzt
  in den Knopf.

## 3.145.205 — 2026-12-13

- **Das Update meldet nicht mehr fälschlich »nicht gestartet«.** Die neue Fassung schreibt
  ihre Marke jetzt im Programmordner; der Hinweis findet sie und schließt.
- **Der alte Prozeß bleibt nach dem Update nicht unsichtbar stehen.** Er beendet sich,
  sobald die neue Fassung läuft — damit die Instanzsperre frei ist.
- **Neu: eine Ende-zu-Ende-Prüfung des Update-Wegs** (Test-Bündel, Fortschritt, Hinweis,
  Marke, Sperre, Neustart), die vor jeder Veröffentlichung läuft.

## 3.145.204 — 2026-12-13

- **Nach dem Update startet die neue Fassung auf dem Mac wirklich.** Die neue Instanz
  schrieb ihre Marke neben die MacOS-Startdatei statt in den Programmordner, und die
  Instanzsperre der alten hielt sie auf — der Hinweis blieb auf »nicht gestartet«. Jetzt
  schreibt die neue Instanz die Marke in den Programmordner und darf als Neustart an der
  Sperre vorbei.

## 3.145.203 — 2026-12-13

- **Testfassung.** Inhaltlich unverändert; die neue Nummer dient dem Nachweis, daß der
  Update-Fortschritt aus 3.145.202 sichtbar ist. Wer sie installiert, bekommt dieselbe
  Fassung mit einer höheren Nummer.

## 3.145.202 — 2026-12-13

- **Der Update-Hinweis ist jetzt wirklich zu sehen.** Die neue Fassung schreibt ihre Marke
  oft, bevor der Hinweis gezeichnet ist; dann verschwand er im selben Augenblick. Er bleibt
  jetzt mindestens 1,6 Sekunden stehen und kommt für diese Zeit nach vorn.
- **Der Fortschritt ist beim Aktualisieren zu sehen.** Bisher lief das Laden ohne Anzeige;
  nur die Statuszeile wurde vorher und nachher gesetzt. Jetzt zeigt ein kleines Fenster
  »Neue Fassung wird geladen …« mit Balken, Prozent und Restzeit — auf dem Mac und auf
  Windows, beim Knopf und bei der automatischen Prüfung.

## 3.145.201 — 2026-12-13

- **Der Selbsttest bleibt nicht mehr am Rechtsklick-Menü hängen.** Ein echtes
  Rechtsklick-Menü hält auf Windows ein lokales Grab; der Lauf stand dort still. Der
  Selbsttest prüft jetzt die Bindung, statt das Menü zu öffnen.

## 3.145.200 — 2026-12-13

- **Der Selbsttest bleibt nicht mehr stehen.** Brach der Lauf ab oder überschritt er die
  Zeitgrenze, wartete das Fenster für immer. Jetzt kommt in jedem Fall ein Bericht mit dem
  Grund; auch der Lauf nach einem Update hat eine Zeitgrenze und beendet sich notfalls.
- **Die Testkarte wird wieder in der richtigen Länge angelegt.** Der Abschnitt stand
  doppelt; die neue 3-Sekunden-Karte wurde von der alten 0,14-s-Karte überschrieben.
- **Windows: WinError 448 gilt als »nicht prüfbar«, nicht als Befund.** Auf Rechnern,
  denen Windows das Durchlaufen einer Verknüpfung verweigert, meldet der Selbsttest
  keinen Fehler mehr, sondern eine Grenze der Umgebung.
- **ffmpeg wird auch mit verkürzter Umgebung gefunden.** Der Weg über das Benutzerprofil
  (`…\Microsoft\WinGet\Links`) wird jetzt zusätzlich geprüft.
- **Ein abgebautes Testfenster ist kein Befund mehr.**

## 3.145.199 — 2026-12-13

- **Nach dem Update bleibt eine Rückmeldung stehen.** Bisher schloß das Fenster, sobald
  die neue Fassung gestartet wurde — bis sie erschien, war der Bildschirm leer. Jetzt
  steht ein Hinweis vorn (»Die neue Fassung ist eingesetzt«), bis die neue Instanz sich
  gemeldet hat; kommt sie nicht, sagt er, was zu tun ist.
- **Der Selbsttest legt seine Testordner dort an, wo Windows sie zuläßt.** Auf manchen
  Rechnern liegt `%TEMP%` auf einer anderen Bereitstellung; Windows verweigerte dort den
  Zugriff (`WinError 448`), und der Selbsttest meldete Befunde, obwohl das Programm in
  Ordnung war. Jetzt liegt der Testordner im Benutzerprofil.
- **Der Selbsttest räumt seine Testordner wieder ab.** Sie blieben bisher liegen.

## 3.145.198 — 2026-12-13

- **Die Hinweise nennen in allen acht Sprachen die Beschriftung, die wirklich am Knopf
  steht.** Nachgetragen: »Bericht erstellen …« (das Menü heißt je Sprache anders),
  »Pedal über USB«, »Tempo speichern« und »Metronom-Klick (hörbar)«. Eine neue Prüfung
  vergleicht jeden zitierten Namen mit den echten Beschriftungen des Fensters und läuft
  in der Gesamtprüfung mit.

## 3.145.197 — 2026-12-13

- **Der Selbsttest prüft die Sicherung mit.** Er legt in einem Temp-Ordner eine Kopie an,
  sichert sie und sieht nach, ob die datierte Sicherung entstanden ist — ohne Pedal.
- **Die Meldung behauptet nicht mehr »externe Platte«.** Ist die Platte nicht eingebunden,
  sichert das Werkzeug auf den lokalen Ersatz; dort steht jetzt »Sicherung angelegt« mit dem
  wirklichen Pfad.
- **Die Hinweise nennen die Knöpfe so, wie sie heißen — in allen acht Sprachen.**
  Auf Deutsch stand »Neu laden«, der Knopf heißt aber »Neu einlesen«; auf Italienisch,
  Portugiesisch, Japanisch, Französisch, Spanisch und Chinesisch zeigten die Hinweise
  ähnlich daneben. Alle Stellen sind abgeglichen (gemessen über die Beschriftungen des
  Werkzeugs selbst, nicht aus dem Quelltext geraten).

- **Der Hinweis im Fenster nennt kein Gerät mehr.** Dort stand »Ordner JamManSoloXT
  aussuchen« — beim JamMan Stereo heißt der Ordner aber `JamManStereo`, beim Delay
  `JamManDelay`. Da der Hinweis gerade dann erscheint, wenn noch kein Gerät erkannt
  wurde, steht jetzt neutral »JamMan-Ordner auf der Karte«.

## 3.145.196 — 2026-12-13

- **Nach dem Holen sichert das Werkzeug die fertige Kopie auf die externe Platte.**
  Ein Kästchen im USB-Fenster schaltet es ein: »Nach dem Holen auf die externe Platte
  sichern«. Die Sicherung liegt unter »intern« im Sicherungsordner, trägt Datum und
  Uhrzeit im Namen, und die letzten fünf bleiben stehen.
- **Auf dem Mac geht die Sicherung über den Finder, wenn macOS das Schreiben verweigert.**
  Dem Werkzeug darf macOS den Zugriff auf Wechseldatenträger verwehren, dem Finder nicht.
  Kopiert wird, nicht verschoben — die geholte Kopie bleibt, wo sie ist.
- **Die Oberfläche ist so groß wie in der Fassung mit dem System-Python.** Die
  Standardschrift war im App-Bündel ein Viertel kleiner, weil dort eine andere
  Tk-Fassung rechnet; daran hingen alle Knöpfe und ihre Beschriftung. Jetzt sind die
  Knöpfe maßgleich (gemessen: »Karte wählen« 111 Pixel in beiden).
- **Lange Hinweise im Fenster werden nicht mehr abgeschnitten.** Sätze wie »Keine Kopie
  geladen …« endeten mitten im Wort am rechten Rand. Sie brechen jetzt auf die Breite des
  Fensters um.

## 3.145.195 — 2026-12-12

- **Die Meldungen des USB-Fensters erscheinen in der gewählten Sprache.** Bisher
  blieben zwei Texte auf Deutsch, auch wenn das Fenster englisch war: »Kein JamMan
  gefunden« und »Keine Antwort vom Pedal«. Beide sind jetzt in allen acht Sprachen
  übersetzt.

## 3.145.194 — 2026-12-12

- **Der Sprachwechsel stürzt nicht mehr ab.** Statt das Fenster im selben Programm neu
  zu bauen, startet die App kurz sauber neu und kommt in der gewählten Sprache zurück.
  Auch alle Texte des USB-Fensters sind danach in der neuen Sprache.
- **Klare Meldung, wenn macOS den Zugriff verweigert.** Darf das Werkzeug nicht in den
  Zielordner schreiben (etwa auf eine externe Platte), sagt es jetzt, was zu tun ist,
  statt still abzubrechen.

## 3.145.193 — 2026-12-12

- **Kein Absturz mehr beim Sprachwechsel.** Das Fenster baut sich beim Wechsel neu;
  auf dem Mac verweigerte die Instanzsperre dem eigenen Prozeß den zweiten Griff —
  es erschien »Das Werkzeug läuft bereits« und danach war kein Fenster mehr da.
  Die Sperre erkennt jetzt den eigenen Neuaufbau. Ein Test hält das fest.

## 3.145.192 — 2026-12-12

- **Der Knopf heißt jetzt »Schriftgröße …«** — und bietet nur noch drei Stufen:
  Klein, Normal, Groß. Mehr braucht es nicht; die Knöpfe selbst ändern ihre Größe
  ohnehin nicht.
- **Das USB-Fenster wechselt die Sprache mit.** Nach einem Sprachwechsel blieb es
  in der alten Sprache stehen (auf Windows gesehen); es wird jetzt geschlossen und
  vom neuen Fenster bei angeschlossenem Pedal von selbst wieder geöffnet.
- **Fehlersuche beim Holen vom Pedal:** Der Vorgang schreibt seinen Beginn
  (Plätze, Ziel, Gerät) und jeden Fehler ins Protokoll `/tmp/jamman-usb.log`.

## 3.145.191 — 2026-12-12

- **Kein »läuft bereits« mehr nach dem Schriftwechsel.** Nach »Übernehmen« startet
  das Fenster neu; die Sperre des alten Fensters war dabei kurz noch belegt. Das
  neue wartet jetzt bis zu drei Sekunden, statt eine Meldung zu zeigen.
- **Der Klick »Ganze Kopie ins Hauptfenster holen« wird protokolliert**
  (/tmp/jamman-usb.log): Platzanzahl, Ziel und der Grund, falls nichts passiert.

## 3.145.190 — 2026-12-12

- **Der Schriftgrößen-Dialog ist in allen acht Sprachen übersetzt.** Die Texte
  dafür wurden zu früh eingetragen und vom späteren italienischen, portugiesischen
  und japanischen Katalog überschrieben; jetzt stehen sie an der richtigen Stelle.

## 3.145.189 — 2026-12-12

- **Die Schriftgröße ist einstellbar.** In der Kopfleiste öffnet **»Schrift …«**
  ein kleines Fenster mit fünf Stufen (Klein, Normal, Groß, Sehr groß, Riesig)
  und dem Hinweis, daß das Fenster danach einmal neu startet. Die Wahl wird
  gespeichert; die Vorgabe entspricht der gewohnten Größe.
- **Die Hülle zeichnet nicht mehr kleiner.** Tk 8.6 zeichnet dieselbe Schrift
  kleiner als Tk 9.x (Menlo 11: Zeilenhöhe 13 statt 18); das wird ausgeglichen.

## 3.145.188 — 2026-12-12

- **Kein Fehlerkasten mehr nach einem Update.** Der Selbsttest nach dem
  Aktualisieren startete das Programm mit dem Skriptpfad; in der Hülle landete
  der Pfad als Befehl in der Kommandozeile (»invalid choice: …/jamman.py«).
  Jetzt startet das Bündel sich ohne Pfad — und der Starter ignoriert einen
  mitgegebenen Pfad zur Sicherheit.
- **Eigene Prüfung dafür:** zwei Tests (mit und ohne Bündel) und die
  Update-Wege bleiben Pflicht vor jeder Veröffentlichung.

## 3.145.187 — 2026-12-12

- **Das Update tauscht auch ein altes Bündel gegen die Hülle.** Wer von einer
  Fassung mit dem alten Startskript aktualisiert, bekommt das neue Bündel
  installiert — und es startet jetzt auch von selbst daraus. Vorher lief der
  Neustart ins Leere, weil die Hülle keinen alten Starter hat.
- **Die Update-Prüfung deckt alle Wege ab:** Hülle→Hülle, Shell→Shell und
  Shell→Hülle. Sie läuft vor jeder Veröffentlichung.

## 3.145.186 — 2026-12-12

- **Das ZIP enthält kein Mac-Bündel mehr.** Dort stand noch das alte Startskript,
  das in der Menüleiste »Python« zeigt. Für den Mac gibt es DMG und PKG mit dem
  universal2-Bündel; die Kommandozeile (JamMan-macOS.command) bleibt im ZIP.

## 3.145.185 — 2026-12-12

- **Der Name in der Menüleiste ist jetzt »JamMan Card Tool«.** Auf dem Mac stand
  dort bisher »Python«, weil das Bündel nur ein Startskript war. Das Bündel führt
  den Code jetzt selbst aus, ist universal2 (Intel und Apple Silicon in einer
  Datei) und bringt Python mit — für DMG und PKG ist nichts zu installieren.
  Die Programmdateien bleiben im Bündel, Updates ersetzen sie wie bisher.
- **Nach jedem Schreiben, Löschen oder Aufrücken stimmt die Liste.** Bisher
  wartete nur ein Schreibweg; jetzt warten alle, bis das Pedal die Änderung
  zeigt. Bleibt sie aus, steht ein Hinweis statt einer falschen Zahl.
- **Der Selbsttest prüft die Nachfrist immer**, auch ohne Fenster und ohne Pedal.
  Die Meldung nennt außerdem die echte Tk-Version, wenn kein Fenster aufgebaut
  wurde.

## 3.145.182 — 2026-12-11

- **Die Zahl der Patches stimmt nach dem Aufspielen.** Das Pedal führt seine
  Ordnerliste erst kurz nach dem Schreiben nach. Das Werkzeug sieht deshalb bis
  zu zehn Sekunden lang nach, bis der geschriebene Platz in der Liste steht —
  vorher meldete es »73 von 73 Patches gelesen«, obwohl es 74 waren. Bleibt der
  Platz aus, steht dort ein Hinweis statt einer zu kleinen Zahl.
- **Der Selbsttest prüft diesen Warteweg mit**, ohne daß ein Pedal
  angeschlossen sein muß.

## 3.145.181 — 2026-12-10

- **Wenn das Aktualisieren scheitert, steht die Lösung oben.** Die Meldung nennt
  zuerst den Weg — neue Fassung von Hand laden, mit Verweis — und erst danach den
  Grund im Klartext. Vorher stand die technische Ursache zuerst; wer nur die erste
  Zeile liest, sah keine Lösung.

## 3.145.180 — 2026-12-10

- **Die Deinstallation entfernt jetzt den ganzen Programmordner.** Auch Reste,
  die der Installer nicht kennt — etwa einen Hilfe-Ordner, den ein
  ZIP-Entpacker unter Windows mit falsch kodiertem Namen angelegt hat —
  verschwinden. 3.145.179 hatte nur die bekannten Namen eingetragen.

## 3.145.179 — 2026-12-10

- **Die Deinstallation unter Windows räumt jetzt vollständig auf.** Bisher
  blieben der Hilfe-Ordner und zwei Dateien der Sicherungs-Automatik liegen —
  und damit der ganze Programmordner. Jetzt verschwindet er restlos.

## 3.145.178 — 2026-12-10

- **Die Fenster und Dialoge tragen das JamMan-Symbol.** Bisher zeigte Tk die
  Python-Rakete — besonders im Update-Dialog auffällig. Das Symbol liegt jetzt
  im Programmordner und wird beim Start gesetzt.

## 3.145.177 — 2026-12-10

- **Der Update-Dialog warnt jetzt auch für ältere Fassungen** — und zwar in allen
  acht Sprachen: Wer von einer älteren Fassung kommt, deren Selbst-Update beim
  Neustart scheitern kann, wird gebeten, die neue Fassung einmal von Hand zu
  installieren.

## 3.145.176 — 2026-12-10

- **Der Neustart nach dem Aktualisieren klappt auch im App-Bündel.** Beim
  Ersetzen wird die alte App umbenannt; der Neustart suchte den Starter noch
  im alten, danach gelöschten Ordner und scheiterte mit einer irreführenden
  Meldung („Laden gescheitert"). Jetzt startet er aus dem neuen Bündel, und die
  Meldung sagt, was wirklich geschah.

## 3.145.175 — 2026-12-10

- **Sicherungen überstehen eine fehlende zweite Platte.** Ist die Platte
  KrausemusiK nicht eingebunden, sichert das Werkzeug lokal und zieht die
  Sicherungen von selbst nach, sobald sie wieder da ist — auf macOS, Linux und
  Windows. Der Selbsttest prüft den Fall mit.

## 3.145.174 — 2026-12-09

- **Die Deinstallation läßt keine Programmreste mehr stehen.** Nach dem
  Deinstallieren blieben `.jamman` (mit `__pycache__`), `sicherung-vor-update`,
  `JamMan Card Tool.app.alt` und Protokolldateien im Programmordner zurück, und
  der Ordner selbst blieb. Der Installer nimmt sie jetzt mit. Die Einstellungen
  des Nutzers (`~/.jamman-werkzeug.cnf`) bleiben ausdrücklich stehen.

## 3.145.173 — 2026-12-09

- **Das Aktualisieren zielt jetzt auf das Bündel, in dem das Werkzeug läuft.**
  Bisher wurde das Ziel aus dem Python-Interpreter abgeleitet: mit Homebrew-Python
  ergab das nichts, mit dem Framework `…/Python.app` — beides ist nicht das
  JamMan-Bündel. Die neue Fassung landete deshalb in `~/Applications`, während das
  Werkzeug in `/Applications` lief; danach standen zwei Fassungen nebeneinander.
  Jetzt wird das Ziel aus dem Skriptpfad abgeleitet.
- **Eine Prüfung wacht darüber:** `tests/test_app_pfad.py` (Abschnitt 11a2) prüft,
  daß das Ziel das laufende Bündel ist und `sys.executable` nicht mehr gelesen wird.

## 3.145.172 — 2026-12-09

- **Der Selbsttest öffnet keine fremden Programme mehr.** Er drückte auch »Hilfe« —
  und auf Linux startete das den Browser samt Editor. Der Prüflauf endete dadurch
  mit Rückgabe 1, obwohl der Selbsttest »keine Befunde« meldete. Jetzt unterbleiben
  Browser, Mailprogramm, Editor und Dateimanager während des Tests.
- **Der Veröffentlicher wartet auf die Pakete der CI** (bis zu 30 Minuten), statt
  sofort zu prüfen und mit einer halbfertigen Veröffentlichung abzubrechen.

## 3.145.171 — 2026-12-09

- **Die Aktualisierung im App-Bündel startet das Werkzeug wieder selbst.** Nach dem
  Ersetzen des Bündels zeigte der Neustart auf ein Arbeitsverzeichnis, das es nicht
  mehr gab; das Werkzeug meldete »Das Laden der neuen Fassung ist gescheitert:
  [Errno 2]«, obwohl die neue Fassung längst installiert war. Jetzt wird geprüft, ob
  der Ordner noch existiert, und die Meldung nennt die Art des Fehlers.
- **Eine Paketinstallation sagt jetzt, wie sie aktualisiert wird.** Liegt das Programm
  unter /usr/lib und gehört root (Debian-Paket), kann es sich nicht selbst ersetzen.
  Statt »Permission denied« steht dort der Weg über die Paketverwaltung.

## 3.145.170 — 2026-12-09

- **»Datei aufs Pedal« schrieb nichts — seit 3.145.165.** Wer eine Datei über den
  Knopf aufspielte, sah einen Fehlerkasten; geschrieben wurde nie. Die
  Schreibfunktion hatte denselben Parameter zweimal (Stoppart und Abbruch), und
  der Aufruf übergab beides. Behoben — der Selbsttest ruft die Funktion jetzt
  genau so auf wie die Oberfläche.
- **Die Erfolgsmeldung nennt Platz und Ziel:** »Aufgespielt: Patch14 — in der
  Kopie auf dem Rechner — nicht im Pedal.« Bisher stand dort nur »Aufgespielt.«
- **Der Hinweis »Dies ist eine Kopie vom Pedal« erscheint jetzt immer**, wenn in
  eine Kopie geschrieben wird — auch wenn sie in einem anderen Ordner liegt.
- **Der Dialog sagt, was er tut:** »Nur in die Kopie auf diesem Rechner (nicht ins
  Pedal)« statt »Kopie auf dem Rechner«.
- **Nach dem Schreiben in eine Kopie fragt das Werkzeug: »Auch ins Pedal?«**
- **»Diese Wahl merken« hält, was es verspricht:** gemerkt werden Platzwahl,
  Platznummer und Speicher — bisher nur »ans Ende« oder »erste Lücke«.
- **Vier Hinweise an Stellen, deren Wirkung man nicht sieht:** Klick-Lautstärke
  (wirkt sofort, nur mit Haken hörbar), Metronom-Klick (nicht in der Aufnahme),
  Ausblenden am Ende (nur bei loop), Lautstärke (ändert die Datei).
- **Die Textprüfung deckt alle acht Sprachen ab.** In it, pt und ja fehlten
  dreizehn Texte; zwölf davon gab es schon, nur mit anderer Einrückung — sie
  erschienen deshalb auf Deutsch. Die Übersetzung findet sie jetzt.

## 3.145.169 — 2026-12-09

- **»Das Werkzeug läuft bereits« ohne offenes Fenster ist behoben.** Die Sperre
  wurde genommen, bevor das Fenster stand. Konnte das Fenster nicht aufgehen
  (nach einem Neustart ist die Sitzung manchmal noch nicht bereit), blieb der
  Prozeß hängen und hielt die Sperre — jeder weitere Start meldete dann »läuft
  bereits«. Jetzt wird gesperrt, nachdem das Fenster steht; außerdem wird die
  Sperrdatei nicht mehr bei jedem Start gekürzt, und die Auskunft »läuft bereits«
  gilt nicht mehr als Fehler.
- **Die Tempo-Spalte steht rechtsbündig.** Zweistellige Werte standen anders als
  dreistellige, die Einheit »BPM« wanderte. Dazu hat die Kopfzeile zwischen
  »Tempo« und »Rhythmus« wieder eine Lücke.

## 3.145.168 — 2026-12-09

- **Der zweite Start meldet keinen Fehler mehr.** Wer das Werkzeug ein zweites Mal
  öffnete, sah die richtige Meldung »Das Werkzeug läuft bereits« — und danach einen
  zweiten Kasten »Ein Fehler ist aufgetreten.«. Ursache: Die Sperre gab den
  Rückgabewert 1 zurück, und der Starter wertete das als Fehlschlag. Jetzt ist die
  Auskunft kein Fehler mehr.
- **Selbsttest auf Windows: kein Hänger mehr.** Der neue Schritt »Auswahllisten
  öffnen und anklicken« öffnete dort das native Menü; das setzt einen Grab und
  kehrt nicht zurück — der Prüflauf hing über drei Stunden. Auf Windows und Linux
  wird das native Menü jetzt nicht mehr geöffnet.
- **Zwei Linter-Befunde behoben** (Schleife statt `any()`, unbenutzter Import).

## 3.145.167 — 2026-12-09

- **Die Auswahlmenüs lassen sich auf dem Mac wieder bedienen.** Sie erschienen als
  eigenes kleines Fenster; mit erzwungenem Fokus nahm der erste Klick nur das
  Fenster in Beschlag, ohne Fokus blieb es leer. Jetzt öffnet sich die Liste als
  Fläche im Fenster — Klick trifft den Eintrag, Escape oder ein Klick daneben
  schließt sie.
- **Ein Klick in die Patchliste hält an, ein Doppelklick startet** (Doppelklick auf
  den laufenden Patch springt an den Anfang). Vorher begann jeder Doppelklick von
  vorn.
- **Die Klick-Lautstärke wirkt sofort.** Bisher wurde sie erst beim nächsten Start
  in die Klick-Spur gebaut; jetzt setzt der Regler den laufenden Klick neu auf.
- **Sortierung »Name« sortiert nach dem Patch-Namen.** Sie sortierte nach dem
  Ordnernamen (Patch01, Patch02 …) und war damit dasselbe wie »Platz«.
- **Klarere Bezeichnungen:** »Platz« statt »Ordner«, »Metronom-Klick (hörbar)«,
  »Freie Plätze nachrücken«, »Sicherungen verwalten«, »Alte Fassung zurückholen«,
  »Tempo messen«, »Laufwerk auswerfen«, Fenstertitel »Speicherkarte«.
- **Hinweise beim Überfahren** für Tempo, Klick-Lautstärke, »Einstellungen
  anwenden« und »beim Start sichern« — abschaltbar über den Haken »Hinweise beim
  Überfahren«; die Einstellung bleibt gespeichert.
- **Das USB-Fenster schneidet die Meldung nicht mehr ab**, wenn die Schrift groß
  ist (kleine Bildschirme, Skala 0,55).
- **Der Selbsttest öffnet jetzt jede Auswahlliste und klickt einen Eintrag an** —
  die Fehlerklasse, die diesen Menüfehler monatelang verborgen hat.

## 3.145.166 — 2026-12-08

- **Der Windows-Installer fragt nicht mehr nach Administratorrechten.** Anlaß:
  Ein stiller Lauf (Selbstaktualisierung, Prüflauf) wählte den Verwaltungsmodus,
  startete sich mit `/ALLUSERS` neu und zeigte eine UAC-Rückfrage; installiert
  wurde für alle Benutzer (`C:\ProgramData\…`). Jetzt bleibt jeder Lauf im
  Benutzerprofil. Ursache war `PrivilegesRequiredOverridesAllowed=dialog` in
  `tools/windows.iss`. Ein Doppelklick war nie betroffen (Manifest
  `asInvoker`) — der stille Weg war es.

## 3.145.165 — 2026-12-08

Sammelfassung: enthält alle Änderungen seit 3.145.99 (Einträge 3.145.100 bis
3.145.159 gelten unverändert). Neu in dieser Fassung:

- **Hilfezeile entlastet.** Unten im Hauptfenster stehen nur noch Doppelklick,
  Esc und Rechtsklick; die Fachwörter der Spalte »Wiedergabe« erklärt darunter
  eine eigene Legende — in jeder Sprache mit ihren eigenen Wörtern.
- **Esc hält die Wiedergabe an.** Die Tippen-Behandlung verschluckte die Taste
  bisher, weil sie nach jedem Tastendruck den Fokus zurückholte.
- **Loop mit Vorspiel:** Beginnt eine Loop-Aufnahme nicht mit der Eins, setzt
  der Klick bei der gemessenen Eins ein statt bei 0 (Patch03: 0,82 s;
  vorher »am Anfang versetzt, dann wandert es«).
- **Fehlertexte in Klartext**, auch beim Aufspielen aus dem Hauptfenster; der
  Stop-Knopf wirkt dort jetzt.
- **Leerzustand erklärt »Kopie« und »Karte«**, wenn noch nichts geöffnet ist.
- **»Kopie geholt: N Patches.«** steht auch in der Statuszeile des Hauptfensters.
- **Die Einblendung bei Unterbrechungen folgt dem Farbsatz.** Vorher war sie
  fest dunkel und paßte im hellen Farbsatz nicht zum Fenster.

## 3.145.159 — 2026-12-08

- **Taktart: Gruppierung erkannt (3/4 gegen 6/8, 4/4 gegen 8/8).** Anlaß: Julius
  arbeitet mit ungeraden Takten; Peace Punchy 6/8 bekam »3«. Jetzt wird geprüft,
  ob sich das Muster erst nach zwei Gruppen wiederholt. Gemessen an 20 Patches:
  vorher 5 von 20 richtig (12 ohne Vorschlag), jetzt **17 von 20**.
- Unsichere Vorschläge werden mit »(unsicher)« gekennzeichnet statt verschwiegen.

## 3.145.134 — 2026-12-08

- **Auch der zweite Abbruch setzt das Holen fort.** Der Merker für den Neustart
  blieb nach dem ersten Versuch stehen, deshalb kam beim zweiten Kabelziehen kein
  Fortschrittsfenster mehr (Julius: »beim zweiten mal kein import fenster«).

## 3.145.133 — 2026-12-08

- **Nach dem Wiedereinstecken passiert jetzt etwas.** Beim Holen blieb der tote
  Anschluß im Zustand stehen; die Warteschleife hielt ihn für verbunden und tat
  nichts (Julius: »kleine meldung kommt nach neu stecken weg aber nichts
  passiert«). Jetzt wird er vergessen, der Anschluß neu aufgebaut und das Holen
  fortgesetzt.

## 3.145.131 — 2026-12-08

- **Meldungen erscheinen auch im Hauptfenster.** Das USB-Fenster versteckt sich
  nach dem Holen — deshalb sah Julius beim Kabelziehen »keine meldung«: der Text
  stand in der Kopfzeile des verborgenen Fensters. Jetzt gehen Unterbrechung und
  der Hinweis »Pedal aus- und einschalten« auch in die Statuszeile des
  Hauptfensters.

## 3.145.130 — 2026-12-08

- **Fehlermeldungen bleiben in der Kopfzeile stehen.** Julius: »keine kopfzeile« —
  das Neuladen überschrieb die Meldung sofort mit dem Kopie-Stand.
- **Toter USB-Anschluß wird erklärt:** Antwortet das Pedal nach rund 15 Sekunden
  nicht, steht in der Kopfzeile »Bitte einmal aus- und einschalten, dann USB neu
  verbinden« — denn ein abgerissener Anschluß im Pedal läßt sich nur so beleben.

## 3.145.129 — 2026-12-08

- **Nach einem Kabelziehen beim Holen läuft es von selbst weiter.** Der bisherige
  Hinweis war ein Dialog und blieb stehen (Julius: »die meldung bleibt stehen«) —
  er blockierte den Selbst-Neuaufbau. Jetzt steht die Meldung nur in der
  Kopfzeile, das Fenster verbindet sich neu und holt die fehlenden Dateien
  selbst nach (bis zu drei Versuche).

## 3.145.128 — 2026-12-08

- **Kein Einfrieren mehr, wenn während einer Kopie die Karte geöffnet wird.**
  Anlaß: Julius' App fror ein; im Protokoll lief eine Kopie bis Patch22 und
  gleichzeitig wurde die Karte im Hauptfenster geöffnet (17:01:15/17:01:19).
  Solange eine Kopie läuft, kommt jetzt keine zweite Nachfrage; der Lauf-Zustand
  wird beim Schließen des Fensters zurückgesetzt.

## 3.145.127 — 2026-12-08

- **Kabelziehen beim Holen wird gemeldet.** Bisher erschien beim Kopieren vom Pedal
  keine Meldung, wenn das Kabel gezogen wurde. Jetzt sagt ein Hinweis, daß die
  Kopie unvollständig ist, und das Fenster verbindet sich von selbst neu; danach
  ergänzt ein zweiter Lauf die fehlenden Dateien.

## 3.145.126 — 2026-12-08

- **Der Fortschrittsbalken beim Holen springt nicht mehr zurück** (Julius: »das
  aufnahme holen fenster ist unruhig«). Die Meldungen kommen je Datei, der Anteil
  begann dabei wieder bei 0. Jetzt behält der Balken den höchsten Stand und läuft
  nur vorwärts.

## 3.145.125 — 2026-12-08

- **Unvollständige Kopie: ein Knopf statt einer Anleitung.** Julius: »gibt es eine
  bessere lösung für dau, die das problem sofort behebt«. Statt der langen
  Erklärung fragt das Werkzeug jetzt »Soll ich die fehlenden Dateien jetzt vom
  Pedal holen?« mit **[Jetzt ergänzen] [Später]**. Ein Klick öffnet das USB-Fenster,
  wählt den richtigen Speicher und holt nur die fehlenden Dateien.

## 3.145.124 — 2026-12-08

- **Die Zielwahl steht jetzt IM Platzdialog.** Julius: »es ist zwar oben sd karte
  gewählt aber ich möchte hier noch mal die ziel auswahl sehen«. Der Dialog zeigt
  Datei, Länge, »Wohin?« (Interner Speicher / SD-Karte), Vorschlag, Erklärung und
  Platz — für Audio und für Patch-Ordner gleich. Wird der Speicher gewechselt,
  liest das Fenster ihn erst und schreibt dann in den gewählten.

## 3.145.123 — 2026-12-08

- **Auch im USB-Fenster fragt der Audio-Import jetzt »Wohin?«** (Julius: »hier
  könnte doch auch eine wohin auswahl sein«): Interner Speicher oder SD-Karte,
  danach Platzwahl. Wird der Speicher gewechselt, liest das Fenster ihn erst und
  fragt dann den Platz — der Vorschlag ist der erste freie Platz dieses Speichers.

## 3.145.122 — 2026-12-08

- **Der Aufspielen-Dialog fragt jetzt »Wohin?«** — Kopie auf dem Rechner (bzw.
  Karte im Laufwerk), **Aufs Pedal — Interner Speicher** oder **Aufs Pedal —
  SD-Karte**. Anlaß: Julius zog das Kabel während eines Imports, der in die Kopie
  auf dem Rechner schrieb — es konnte keine Meldung geben, weil das Pedal gar
  nicht beteiligt war. Mit »Aufs Pedal« läuft der Import über USB im USB-Fenster.

## 3.145.121 — 2026-12-08

- **Im Aufspielen-Dialog läßt sich ein bestimmter Platz wählen** (Julius: »hier
  möchte ich auch einen belegten patch wählen können«). Dritter Punkt »Auf einen
  bestimmten Platz« mit Zahlenfeld; daneben steht »Frei.« oder »Belegt — der alte
  Patch wird vorher gesichert.«. Die Sicherung landet unter
  `vor-ueberschreiben/PatchNN/<Zeitstempel>`.

## 3.145.120 — 2026-12-08

- **»Aufspielen« zeigt einen Fortschritt.** Der Vorgang lief im Hauptfaden, das
  Fenster stand still (Julius: »nach aufspielen seh ich keinen fortschrittsbalken«).
  Jetzt läuft er im Hintergrund, ein Balken pulsiert mit »Wandle und schreibe …«,
  und am Ende steht »Aufgespielt.« in der Statuszeile.

## 3.145.119 — 2026-12-08

- **Die Kartenwarnung sagt jetzt, was zu tun ist.** Statt Dateipfaden nennt sie
  die Plätze (»3 Plätze ohne Tonspur: Patch04, Patch10, Patch37«), stellt klar,
  daß die geöffnete Karte bzw. Kopie gemeint ist und nicht das Pedal, und nennt
  den Weg: im USB-Fenster den Speicher wählen und »Ganze Kopie ins Hauptfenster
  holen …« noch einmal drücken — vorhandene Dateien werden übersprungen.

## 3.145.118 — 2026-12-08

- **Der Aufspielen-Dialog im Hauptfenster sagt jetzt mehr.** Die Länge steht als
  »9:30« (vorher »570.00 s«), es steht das **Ziel** da — bei einer geladenen Kopie
  ausdrücklich »Kopie auf dem Rechner — nicht aufs Pedal« — und die Frage heißt
  »An welche Stelle?« statt »Wohin soll der neue Patch?«.

## 3.145.117 — 2026-12-08

- **Platzdialog: Lesbarkeit.** Die Länge steht als »9:30« da (vorher »9:30.0«),
  die Speicherzeile ist kürzer (»Interner Speicher (oben umschaltbar)«), und das
  Fenster bekommt seine Größe aus dem Inhalt — vorher war das Eingabefeld unten
  abgeschnitten.

## 3.145.116 — 2026-12-08

- **Der Platzdialog sagt jetzt, was er tut.** Er zeigt die **Länge** der Datei,
  den **Speicher** mit dem Hinweis, wo man ihn wechselt (»oben im Fenster«), den
  Vorschlag mit Begründung und den Satz »Die Datei wird auf 44,1 kHz gewandelt
  und als neuer Patch geschrieben.«
- **Zu lange Dateien werden vor der Platzfrage abgefangen** — bisher erfuhr man
  es erst nach dem OK.

## 3.145.114 — 2026-12-08

- **Der Platzdialog kommt wieder.** In 3.145.113 fehlte die Funktion, die den
  ersten freien Platz vorschlägt — der Aufruf stand da, die Definition nicht.
  Folge: Nach der Dateiauswahl passierte nichts (NameError). Jetzt ist der
  Helfer da; die Vorgabe ist der erste freie Platz (bei belegten 1–19 und 50
  also Patch20).

## 3.145.113 — 2026-12-08

- **Der Platzdialog schlägt den ersten FREIEN Platz vor** (Julius: »was nicht dau
  ist die patch 50 vorgabe«). Vorher stand dort immer »Patch50« — auch wenn der
  Platz belegt war, und dann kam die Sicherungsfrage. Jetzt wird der erste freie
  Platz des gelesenen Speichers angeboten; jeder andere Name geht weiterhin.

## 3.145.112 — 2026-12-08

- **Der Selbst-Neuaufbau läuft jetzt wirklich.** Er wurde aus dem Arbeitsfaden
  angestoßen — dort greift `after()` von Tk nicht, die Meldung verpuffte. Jetzt
  geht der Auftrag über die Warteschlange in den Hauptstrang: Fehlermeldung →
  »Warte auf das Pedal — Kabel wieder einstecken …« → Verbinden → Frage nach dem
  unvollständigen Platz.

## 3.145.110 — 2026-12-08

- **Einstecken wirkt jetzt.** Nach einem Kabelziehen heißt der USB-Anschluß oft
  anders (usbmodem12201 → 21101); das Fenster hielt den alten und schwieg.
  Jetzt wird der gemerkte Anschluß vergessen, wenn er nicht antwortet, und alle
  Anschlüsse werden durchsucht.
- **Das Fenster wartet auf das Pedal.** Statt eines einzelnen Versuchs wird alle
  2,5 Sekunden neu verbunden (bis zwei Minuten) — mit dem Hinweis »Warte auf das
  Pedal — Kabel wieder einstecken …«. Danach kommt die Frage nach dem
  unvollständigen Platz von selbst.

## 3.145.109 — 2026-12-08

- **Nach einem Verbindungsabbruch baut das Fenster den Anschluß selbst neu auf.**
  Bisher blieb es nach einem gezogenen Kabel mit einem toten Anschluß sitzen;
  die Frage nach dem unvollständigen Platz konnte deshalb nicht kommen. Jetzt
  wird nach einem Verbindungsfehler nach 1,5 s neu verbunden — danach kommt die
  Frage von selbst.

## 3.145.108 — 2026-12-08

- **Die Frage nach einem unvollständigen Platz kommt jetzt auch nach dem
  Wiedereinstecken.** Bisher wurde nur einmal je Fenster geprüft; nach
  »Liste neu lesen« oder einer neuen Verbindung blieb sie aus.

## 3.145.107 — 2026-12-08

- **Unvollständige Plätze werden beim nächsten Verbinden angeboten.** Bricht ein
  Schreiben ab (etwa Kabel gezogen), merkt sich das Werkzeug den Platz. Beim
  nächsten Verbinden fragt es: »Der Platz PatchNN ist unvollständig — das
  Schreiben wurde unterbrochen. Jetzt löschen?« Nach dem Löschen bleibt die
  Meldung stehen. Ist der Platz schon weg, wird der Merker still gelöscht.

## 3.145.106 — 2026-12-08

- **Kabel gezogen mitten im Schreiben:** Läßt sich der angefangene Platz nicht
  mehr aufräumen (weil die Verbindung weg ist), sagt das Fenster es jetzt:
  »… der angefangene Platz konnte nicht entfernt werden. Bitte nach dem
  Verbinden im USB-Fenster löschen.« Vorher blieb der halbe Platz am Pedal
  stehen, ohne daß jemand es erfuhr.

## 3.145.105 — 2026-12-08

- **Abbruch meldet sich in einem Satz:** »Abgebrochen — der angefangene Platz
  wurde entfernt.« Vorher überschrieb die zweite Meldung die erste, so daß die
  Aufräum-Meldung nie zu sehen war (am Pedal gesehen).

## 3.145.104 — 2026-12-08

- **Kein Schreiben in den falschen Speicher.** Nach einem fehlgeschlagenen
  Speicherwechsel blieb der Pfad des alten Speichers stehen; geschrieben wurde
  dann dorthin. Jetzt wird der Pfad beim Fehler geleert, und geschrieben wird nur,
  wenn der gelesene Speicher zu der Wahl oben paßt — sonst kommt ein Hinweis.
- **Kein toter Platz nach Abbruch.** Bricht das Schreiben ab, wird der
  angefangene Platz wieder entfernt und das gesagt.
- **Die Erfolgsmeldung bleibt stehen** und nennt den Speicher:
  »Fertig: Patch50 — Name (Interner Speicher)«.
- **Der Hinweis nennt den richtigen Knopf:** »Erst „Liste neu lesen“ drücken«
  statt »Neu laden«.
- **Der Platzdialog zeigt Datei (oder Ordner) und Speicher**, bevor geschrieben wird.
- **Fehlende Karte wird als solche gemeldet** — nicht nach 45 Sekunden als
  »Das Pedal antwortet nicht«.

## 3.145.103 — 2026-12-08

- **Beim Aufspielen wird der Speicher gefragt.** »Datei aufs Pedal« fragt jetzt,
  ob der neue Patch in den **internen Speicher** oder auf die **SD-Karte** soll —
  und zwar auch auf dem USB-Weg. Bisher landete er in dem Speicher, der im
  USB-Fenster zuletzt gewählt war.

## 3.145.102 — 2026-12-08

- **»Datei aufs Pedal« kann dasselbe wie »Audio aufs Pedal …«.** Steckt die
  Karte nur im Pedal, nimmt der Knopf im Hauptfenster jetzt denselben Weg über
  USB: Audiodatei wählen, umwandeln, als neuen Patch schreiben, Größe prüfen.
  Bisher blieb nur der Hinweis »Erst eine Karte wählen«. Damit ist der Knopf
  auch ohne Kartenlaufwerk bedienbar.

## 3.145.101 — 2026-12-08

- **»Audio aufs Pedal …« ist jetzt ein Knopf.** Der Weg (Audiodatei wählen,
  umwandeln, als neuen Patch schreiben) stand bisher nur im Menü »Schreiben«
  des USB-Fensters; jetzt sitzt er sichtbar neben der Speicherwahl.
- **Schreiben über USB prüft jetzt die Größe jeder Datei.** Bisher wurde
  geschrieben und gehofft: Ein halb übertragenes WAV blieb am Pedal als toter
  Platz stehen, ohne daß es jemand merkte. Jetzt wird nach jeder Datei die
  Größe verglichen — wie es `ARCHITEKTUR.md` für den USB-Weg immer schon
  versprach. Bei Abweichung bricht das Werkzeug mit einer klaren Meldung ab,
  statt einen unbrauchbaren Platz zu hinterlassen.

## 3.145.100 — 2026-12-08

- **Zwei Knöpfe heißen jetzt, was sie tun** (Vorschlag von Thomas): »1 finden«
  heißt »BPM Analyse«, »1 hier (T)« heißt »Eins setzen«. Die Übersetzungen sind
  angepaßt.
- **»BPM Analyse« zeigt drei Nachkommastellen** (Thomas: 132,40 statt 132,397 —
  die Messung war genauer, das Feld rundete).
- **»Datei aufs Pedal« unter Linux.** Der Dialog »Aufspielen« öffnete sich hinter
  dem Hauptfenster — der Klick wirkte, als passiere nichts. Er wird jetzt nach vorn
  geholt und bekommt den Fokus; dasselbe gilt für den Selbsttest-Dialog.

## 3.145.99 — 2026-12-08

- **Selbsttest: Knopfprüfung unabhängig von der Sprache.** Die Prüfung aus 3.145.92
  suchte den Knopf über seinen übersetzten Text; im CI (xvfb, französisch) fand sie
  ihn nicht und meldete einen Befund, obwohl der Knopf in Ordnung war. Jetzt nimmt
  sie ihn direkt aus der GUI (deutscher Schlüssel).

## 3.145.98 — 2026-12-07

- **Auswahlmenüs (macOS) sind wieder gut bedienbar.** Der Menü-Fix aus 3.145.97
  hatte einen Fehler: Das eigene Fenster entstand gar nicht (ein Menü ist kein
  Widget als Elternteil), die Auswahl fiel auf das native Menü zurück. Jetzt hat
  es große Zeilen, Hover und schließt erst bei Klick.

## 3.145.97 — 2026-12-07

- **Kein Absturz mehr beim Rechtsklick (macOS).** Das native Kontextmenü
  (`tk_popup`) blockiert unter macOS 27/Tk 9 den Eventloop und reißt das Programm
  mit SIGABRT ab. Auf dem Mac erscheint das Menü jetzt als eigenes kleines Fenster;
  Windows und Linux behalten das gewohnte Menü.

## 3.145.96 — 2026-12-07

- **Nur noch ein Fenster.** Unter Windows ließ sich das Werkzeug durch Doppelklick
  mehrfach starten; die Instanzen arbeiteten dann auf derselben Karte gegeneinander.
  Jetzt sperrt ein Griff auf `~/.jamman-werkzeug.lock` (msvcrt bzw. fcntl), und der
  zweite Start meldet, daß das Werkzeug bereits läuft.

## 3.145.95 — 2026-12-07

- **»1 finden« ist deutlich verlässlicher.** An 37 Patches einer Karte gemessen:
  vorher 5 richtig, jetzt **36**. Drei Ursachen waren es: die Feinmessung rechnete
  mit Anschlag-STÄRKEN statt Zeiten; die Fenster waren fest auf 60 s (kurze Stücke
  blieben ungemessen) und verwarfen jede Drift als Streuung; und das eingetragene
  Tempo war nur bei kurzen Loops ein Kandidat. Jetzt ist es Vorwissen, und ein
  kleiner Meßfehler (unter 5 %) weicht ihm.
- **Der Klick folgt den gemessenen Schlägen**, nicht mehr einem festen Raster —
  bei schwankendem Material läuft er mit der Aufnahme.
- **Die Trefferquote** liest die volle Hüllkurve (Snare/Hi-Hat) statt der tiefen.
- **Die Fassung steht wieder oben rechts im Fenster.**
- **Absturz behoben:** bei zwei Patches brach »1 finden« mit »tuple object does not
  support item assignment« ab.

## 3.145.94 — 2026-12-07

- **»Datei aufs Pedal« war tot, sobald die Karte erst nach dem Start kam.** Der
  Knopf wurde ohne Karte gesperrt und nie wieder entsperrt. Jetzt gibt
  `knopf_zustand` die kartenabhängigen Knöpfe frei, sobald eine Karte da ist.
- **Selbstaktualisierung in der installierten App** (aus 3.145.93): Der Starter
  wird auch eine Ebene höher gesucht.

## 3.145.93 — 2026-12-07

- **Selbstaktualisierung in der installierten App.** Der Neustart nach dem Update
  suchte den Starter nur im Programmordner; in der .app liegt er eine Ebene höher
  (`Contents/Resources/programm/`). Deshalb endete »Neue Fassung holen« mit
  »[Errno 2] No such file or directory«. Jetzt wird auch dort gesucht.

## 3.145.92 — 2026-12-07

- **Schreiben auf die Karte nach dem Start.** Wurde die Karte erst nach dem Öffnen
  gewählt, blieb das Werkzeug im Nur-Lesen-Modus (NUR_LESEN wurde nur auf True
  gesetzt, nie zurück). Jetzt setzt jede Kartenprüfung den Zustand neu.
- **»Datei aufs Pedal« im Hauptfenster.** Der Weg über das USB-Fenster entfällt:
  Datei, Platz und Tempo in einem Fenster, ein Knopf.


- **Windows: Klick und Ton gleichzeitig.** Die Wiedergabe lief über `winsound`,
  das nur einen Ton gleichzeitig spielt — mit eingeschaltetem Metronom brach der
  Ton ab. Jetzt läuft sie über `ffplay` (eigener Prozeß, ohne Konsolenfenster),
  und der Klick geht als eigene Spur daneben — wie auf dem Mac.
- **Kleine Bildschirme (Windows 1280×768): nichts mehr abgeschnitten.** Die
  Mindesthöhe des Fensters ist an den Bildschirm gebunden, die Startgröße auf den
  freien Platz begrenzt; bei knappem Platz hat die Liste 3 statt 8 Zeilen und die
  Wellenform ist flacher.
- **Zeitachse auch im kleinen Fenster.** Das Zeichnen nahm eine Mindesthöhe von
  40 Punkten an und malte die Achse außerhalb der Fläche — sie war unsichtbar.
- **Kartenprüfung unterscheidet Karte und Kopie.** Ein geholter Ordner liegt auf
  der Festplatte; NTFS und Platznamen wie „Patch200" erscheinen dort nur noch als
  Hinweis. Fehlende Aufnahmen bleiben eine Warnung.
- **Sprachwechsel hält den Ton an.** Beim Umschalten der Sprache wird das Fenster
  neu gebaut; dabei lief die Wiedergabe im alten Fenster weiter und ließ sich nicht
  mehr stoppen. Jetzt werden alle Töne vorher angehalten, und die vorher markierte
  Zeile ist danach wieder gewählt — die Wellenform ist also gleich wieder da.
- **Beim Schließen klingt nichts weiter.** Die Töne laufen als eigene Prozesse und
  überlebten das Fenster; jetzt werden sie beim Beenden und beim Programmende
  angehalten (auch der Metronom-Klick).
- **»1 finden« merkt sich das Ergebnis je Datei** (Pfad, Größe, Änderungszeit).
  Der erste Lauf auf einem langen Stück dauert rund 45 s (sieben Fenster für die
  genaue Messung), der zweite ist sofort da.

## 3.145.91 — 2026-12-07

- **Windows: Klick und Ton gleichzeitig.** Die Wiedergabe lief über `winsound`,
  das nur einen Ton gleichzeitig spielt — mit eingeschaltetem Metronom brach der
  Ton ab. Jetzt läuft sie über `ffplay` (eigener Prozeß, ohne Konsolenfenster),
  und der Klick geht als eigene Spur daneben — wie auf dem Mac.
- **Kleine Bildschirme (Windows 1280×768): nichts mehr abgeschnitten.** Die
  Mindesthöhe des Fensters ist an den Bildschirm gebunden, die Startgröße auf den
  freien Platz begrenzt; bei knappem Platz hat die Liste 3 statt 8 Zeilen und die
  Wellenform ist flacher.
- **Zeitachse auch im kleinen Fenster.** Das Zeichnen nahm eine Mindesthöhe von
  40 Punkten an und malte die Achse außerhalb der Fläche — sie war unsichtbar.
- **Kartenprüfung unterscheidet Karte und Kopie.** Ein geholter Ordner liegt auf
  der Festplatte; NTFS und Platznamen wie „Patch200" erscheinen dort nur noch als
  Hinweis. Fehlende Aufnahmen bleiben eine Warnung.
- **Sprachwechsel hält den Ton an.** Beim Umschalten der Sprache wird das Fenster
  neu gebaut; dabei lief die Wiedergabe im alten Fenster weiter und ließ sich nicht
  mehr stoppen. Jetzt werden alle Töne vorher angehalten, und die vorher markierte
  Zeile ist danach wieder gewählt — die Wellenform ist also gleich wieder da.
- **Beim Schließen klingt nichts weiter.** Die Töne laufen als eigene Prozesse und
  überlebten das Fenster; jetzt werden sie beim Beenden und beim Programmende
  angehalten (auch der Metronom-Klick).
- **»1 finden« merkt sich das Ergebnis je Datei** (Pfad, Größe, Änderungszeit).
  Der erste Lauf auf einem langen Stück dauert rund 45 s (sieben Fenster für die
  genaue Messung), der zweite ist sofort da.

## 3.145.90 — 2026-12-07

- **Die Statuszeile unter der Wellenform ist wieder übersetzt.** Ihr Schlüssel
  wich in den Leerzeichen von den Sprachdateien ab (»%s • %s« statt
  »%s   •   %s«); deshalb blieb sie in allen Fremdsprachen deutsch. Gefunden
  vom Funktionstest in Japanisch (»ドイツ語テキスト: Spur«).

## 3.145.89 — 2026-12-07

- **»1 finden« mißt das Tempo für lange Aufnahmen genauer.** Bei Stücken über
  vier Minuten wich der Klick nach ein paar Minuten hörbar ab: Das gemessene
  Tempo war um 0,05 BPM zu niedrig, und das sind nach sechs Minuten schon
  0,09 s. Jetzt wird bei langen Aufnahmen zusätzlich die Lage der Anschläge an
  mehreren Stellen ausgewertet (Wildflower: 159,95 → 160,01 BPM).

## 3.145.88 — 2026-12-07

- **Der Klick bleibt beim Springen in der Wellenform.** Wer die Wiedergabe mit
  einem Klick in die Spur neu ansetzte, verlor den Metronom-Klick: dieser Weg
  startete den Ton ohne Klick-Spur. Jetzt wird sie ab der Sprungstelle
  aufgesetzt (Julius: »beim stoppen und wieder starten in der Wellenform ist
  der Klick weg«).

## 3.145.87 — 2026-12-07

- **»1 finden« startet keinen Klick mehr.** War »Klick (Ton)« angekreuzt, lief
  nach dem Tempofinden eine Klick-Spur los, obwohl nichts abgespielt wurde: Der
  Taktgeber setzte sie bei jeder Änderung der BPM neu auf. Jetzt beginnt sie nur
  noch mit der Wiedergabe (Julius: »bei tempo finden geht einfach der klick los«).

## 3.145.86 — 2026-12-07

- **Unter zwei Sekunden im Bild steht der Strich, die Welle zieht durch.** Bei
  höchster Zoomstufe wäre der Durchlauf kürzer als ein Wimpernschlag; dann hält
  die Marke ein Viertel der Breite, und die Wellenform läuft darunter durch —
  wie in einer DAW. Darüber läuft der Strich wie bisher durchs Bild.

## 3.145.85 — 2026-12-07

- **Der rote Strich läuft beim Abspielen sichtbar durch das Bild.** Er wurde beim
  Nachschieben auf die Mitte gesetzt und blieb dort stehen; jetzt steht er am
  linken Zehntel und wandert bis zum rechten Rand, dann rückt der Ausschnitt
  weiter (Julius: »Marke bleibt mittig stehen«).

## 3.145.84 — 2026-12-07

- **Die Wellenform läuft beim Abspielen mit.** War die Marke aus dem Bild
  gelaufen, wurde nur der rote Strich weiterbewegt und der Ausschnitt still
  nachgeschoben — das Bild blieb stehen, und die Marke schien stillzustehen.
  Jetzt wird nachgezeichnet (Julius: »bei höchster Zoomstufe friert die
  Wellenform ein, Cursor steht«).

## 3.145.83 — 2026-12-07

- **Zeitachse in der Wellenform.** Unter der Spur stehen Minuten und Sekunden
  (»1:30«); beim Zoomen wird der Abstand feiner, die Beschriftung folgt dem
  Ausschnitt.

## 3.145.82 — 2026-12-07

- **»aus Länge …« und »Tempo speichern« stehen beim Metronom.** Sie hingen am
  rechten Fensterrand, weit weg von Tempo und Taktart (Julius: »falsche Stelle,
  zu weit weg vom Metronom«). Jetzt folgen sie unmittelbar nach dem
  Taktart-Feld.

## 3.145.81 — 2026-12-07

- **Klick-Lautstärke und Klang stehen wieder beieinander.** Beim Verteilen der
  unteren Zeilen war »Klang« an den rechten Rand gerutscht; für Einsteiger war
  der Bezug zum Metronom nicht mehr erkennbar (Julius). Beide stehen jetzt
  direkt hintereinander.

## 3.145.80 — 2026-12-07

- **USB-Fenster und Fortschritt bleiben im Vollbild über dem Hauptfenster.**
  Ohne `transient` öffnete macOS für beide einen eigenen Vollbild-Platz. Jetzt
  sind sie Kinder des Hauptfensters; das `-topmost` des USB-Fensters ist
  entfernt, damit das Hauptfenster bedienbar bleibt.
- **Der Namensdialog** ist ebenfalls `transient`; er bleibt beim Umbenennen
  im Vollbild über dem Hauptfenster.

## 3.145.79 — 2026-12-07

- **Die unteren Zeilen nutzen die Fensterbreite.** Die Knopf-Gruppen werden
  mit dehnbaren Zwischenräumen über die Breite verteilt (die Knöpfe behalten
  ihre Größe); »aus Länge/Tempo speichern« stehen rechts, »Klang« rechts, die
  Lautstärke-Rücknahme am rechten Rand. Vorher blieb rechts neben den Knöpfen
  und Feldern alles leer.

## 3.145.78 — 2026-12-07

- **Die Tabelle wandert jetzt wirklich beim Ziehen mit.** Auf macOS laufen
  after-Zeitgeber während des Live-Ziehens nicht; der Neuaufbau der Spalten
  wurde deshalb erst nach dem Loslassen (oder im Vollbild) ausgelöst. Jetzt
  wird direkt im Größenereignis neu verteilt (höchstens alle 30 ms).

## 3.145.77 — 2026-12-07

- **Die Tabelle wandert beim Ziehen mit.** Das Neuverteilen der Spalten wurde
  bei jedem Fensterereignis neu angestoßen und kam während des Ziehens nie
  dran — die Spalten sprangen erst nach dem Loslassen (oder im Vollbild).
  Jetzt wird höchstens alle 30 ms neu verteilt, sobald sich die Breite ändert;
  die Tabelle folgt dem Griff.

## 3.145.76 — 2026-12-07

- **Tabelle verteilt die Spalten über die Fensterbreite.** Bisher stand die
  Tabelle mit fester Breite (976 px) links; auf einem breiten Fenster blieb
  rechts alles leer, während die Knopfreihen früher mitwuchsen. Jetzt rechnet
  sie nach jedem Ziehen (und im Vollbild) mit der tatsächlichen Listenbreite:
  Name, Dauer, Ende, Wiedergabe, Tempo und Rhythmus verteilen sich; Auswahl
  und Ausschnitt bleiben erhalten.
- **Keine 1300-px-Grenze mehr.** Die Begrenzung war nur gegen die früher
  mitwachsenden Knöpfe nötig; die Knöpfe behalten jetzt ihre natürliche
  Breite, die Tabelle nutzt die volle Fensterbreite.

## 3.145.75 — 2026-12-07

- **Knöpfe behalten ihre natürliche Breite.** Auf einem breiten Fenster wuchsen
  die Knopfreihen unten meterweit mit, während die Tabelle links stehen blieb.
  Jetzt stehen die Knöpfe links und behalten ihre Größe; die Tabelle bleibt
  bündig darüber.
- **Fensterbreite höchstens 1300 px.** Eine gespeicherte Übergröße (etwa
  2750 px auf einem 2560er Bildschirm) wird beim Start zurückgeschnitten. So
  bleiben Fenster, Tabelle und Knöpfe in einer ruhigen Breite.

## 3.145.73 — 2026-12-07

- **Kopfleiste in zwei Zeilen.** Bei 1280 px wurde in Französisch und Spanisch
  »Neue Fassung holen« links abgeschnitten. Die Aktionen (Pedal, Neue Fassung,
  Hilfe, Selbsttest, Spenden) stehen jetzt in Zeile 1, Sprache/Darstellung/
  Beenden in Zeile 2.
- **Lautstärke und Klang in eigener Zeile.** In Französisch/Spanisch fiel das
  Klang-Auswahlfeld bei 1280 px rechts aus dem Fenster. Es steht jetzt mit der
  Klick-Lautstärke unter dem Metronom; der Ton ist damit in allen Sprachen
  erreichbar.
- **Kurzbefehle bleiben sichtbar.** Die Liste zeigt mindestens acht Zeilen und
  wächst mit dem Fenster; die Fenstergröße kann nicht mehr unter den Inhalt
  gezogen werden. Vorher fiel die dritte Hinweiszeile unten heraus.
- **Fenster schneidet den Inhalt nicht mehr ab.** Eine gespeicherte Fenstergröße
  wurde unverändert übernommen; neue Zeilen lagen dadurch außerhalb des Fensters.
  Nach dem Aufbau wächst das Fenster jetzt auf die nötige Höhe (höchstens bis
  zum Bildschirm). Auf 1024 px hohen Bildschirmen entfallen die drei
  Hinweiszeilen am unteren Rand.

## 3.145.72 — 2026-12-07

- **»1 finden« — Tempo und Eins aus dem Audio.** Neben dem Metronom stehen jetzt
  »1 finden« und »1 hier (T)«. »1 finden« mißt das Tempo des gewählten Patches
  (Spektralfluß, Autokorrelation, dynamische Programmierung; bei kurzen Loops
  zusätzlich Abgleich mit der Länge auf ganze Takte) und trägt es ins BPM-Feld
  ein. Bei langen Aufnahmen zählt der eingetragene BPM-Wert nicht als Hinweis
  (Wildflower stand auf 90, richtig sind 160); bei kurzen Loops schon.
  Die Eins wird nur übernommen, wenn zwei Fenster (60 und 90 s) dieselbe
  Phase zeigen und die Zuversicht reicht; sonst sagt die Statuszeile »Eins
  unsicher« und bittet, beim Abspielen auf der Eins die Taste **T** (oder
  »1 hier (T)«) zu drücken. Der Klick beginnt dann beim nächsten Taktanfang.
- **Taktart-Vorschlag.** Bei langen Aufnahmen schätzt das Werkzeug die Taktart
  aus der Harmonik (bei Wildflower 7/8: sie wiederholt sich alle 7 Schläge).
  Sie wird nur vorgeschlagen (»Taktart 7 übernehmen«); erst dieser Knopf setzt
  das Feld, »Tempo speichern« schreibt es in den Patch. Kurze Loops und
  unsichere Fälle bekommen keinen Vorschlag.
- **Pfeiltasten in der Liste.** ↑/↓ gehen jetzt von der markierten Zeile aus,
  nicht von der »aktiven« (die stand nach dem Laden auf 0 — Patch10 + ↑ sprang
  zu Patch01).
- **USB-Fenster nach dem Holen versteckt.** Nach »Ganze Kopie ins Hauptfenster
  holen …« bleibt es nicht mehr im Hintergrund offen; es wird versteckt (nicht
  zerstört), der nächste Klick holt es zurück. Der Ton-Import läuft derweil am
  Hauptfenster weiter.
- **Klick läuft als eine Spur mit dem Ton.** Der Metronom-Klick wurde bisher
  Schlag für Schlag über je ein eigenes `afplay` gestartet; dessen Startzeit
  verschob ihn um einige Zehntel — bei 85 BPM hörte Julius ihn »immer im
  Offbeat«. Jetzt wird eine WAV-Spur mit allen Klicks gebaut und zusammen mit
  dem Ton gestartet. Bei Tipp und Tempowechsel während der Wiedergabe wird die
  Spur ab der aktuellen Position neu aufgesetzt. Die Spur endet mit dem Ton
  (kein Nachklick in die Stille); eine noch laufende alte Spur wird bei jedem
  neuen Abspielen angehalten.
- **Metronom: erster Klick kam einen Takt zu spät.** Beim Start lag die Eins
  (0 s) um Millisekunden hinter der aktuellen Position, und die Regel »liegt sie
  davor, nimm den nächsten Takt« schob den Klick um einen ganzen Takt nach hinten
  (bei Patch10 2,82 s). Jetzt gilt eine Toleranz von 50 ms: liegt die Eins höchstens
  50 ms zurück, klickt es sofort.
- **»Aufnahmen holen« statt »Töne holen«.** Der Fortschrittsdialog zeigt Prozent
  und Restzeit mit einer Nachkommastelle (98,4 % · noch 1,0 s) und ist breiter,
  damit die Zeile »45,0 von 78,8 MB« nicht mehr abgeschnitten wird.
  Anlaß: Julius' Wildflower-Aufnahme; der alte Prototyp suchte nur ±4 % um den
  eingetragenen Wert und traf 154,4 statt 160 BPM.

## 3.145.71 — 2026-12-06

- **Tempo nachträglich ändern.** Ein aufgespielter Patch ließ sein Tempo nicht mehr
  korrigieren — danach wurde nur beim Aufspielen gefragt. Jetzt stehen BPM und Taktart
  direkt neben dem Metronom; »Übernehmen« schreibt sie in den Patch. »aus Länge …«
  rechnet das Tempo aus der Aufnahme (derselbe Dialog wie beim Aufspielen). Geschrieben
  werden BeatsPerMinute, die Taktart (BeatsPerMeasure) und BpmValidated; vorher wird
  gesichert, danach lädt die Liste neu.
- **Metronom für den gewählten Patch.** Das Solo XT blinkt nicht zum Tempo. Der Punkt
  blinkt jetzt immer zum gewählten Patch; das Ankreuzfeld schaltet nur den hörbaren
  Klick. BPM und Taktart stehen daneben und lassen sich mit »Übernehmen« in den Patch
  schreiben. Klick-Lautstärke (Schieberegler, auch mit dem Mausrad) und Klang (Betonung
  auf Schlag 1, hoher Tick oder tiefer Klick) sind einstellbar. Stopp hält den Klick an;
  der nächste Start setzt ihn fort. Am Ende einer Wiedergabe hört der Klick auf — auch
  der Schlag auf die Schlußzeit wird ausgelassen. Der Klick beginnt mit dem Track auf der
  Eins. Der Taktgeber rechnet gegen `time.monotonic()`, damit er nicht wandert.
- **Versehentliches Verschieben gebremst.** Ein Klick auf eine Zeile markiert nur;
  gezogen wird erst nach deutlicher Bewegung (16 Punkte). Beim Ziehen bleibt nur die
  gezogene Zeile markiert; die eingebaute Listbox-Auswahl ist abgeschaltet. Der
  Einfüge-Marker ist dunkel; ein Ablegen in der unteren Hälfte der Zielzeile fügt
  dahinter ein (vorher war genau das ein No-op). Ein doch verschobener Patch läßt sich
  mit »Rückgängig« über eine kurze Frage zurückholen, ohne den großen Sicherungsdialog.
  »Rückgängig« steht jetzt bei der Sortierung und ist nach dem Ablegen sofort aktiv.
- **Rechtsklick-Menü auf der Liste.** Ein Rechtsklick auf einen Patch öffnet Anhören,
  Stopp, Umbenennen, Platz ändern, Tempo ändern, Beschreibung, Lücken entfernen,
  Löschen und Rückgängig. »Rückgängig« ist nur aktiv, wenn gerade ein Verschieben
  zurückzunehmen ist — sonst bleibt der große Sicherungsweg beim Knopf.
- **Lautstärke rückgängig …** steht jetzt neben dem Lautstärke-Feld statt bei den
  Sicherungen.
- **Hauptknöpfe auf DAU-Tauglichkeit geprüft.** Die Gruppen tragen eine Legende;
  »Datei teilen« sitzt bei der Karte, »Alle angleichen« bei Bearbeiten, »Lücken
  schließen« bei der Sortierung. »Löschen« ist rot, »Hilfe« öffnet die Anleitung.
  »Tauschen« funktioniert mit Cmd **oder** Strg; Eingaben übernehmen mit Enter.
  »Aktualisieren« heißt »Neue Fassung holen«, »Neu laden« heißt »Neu einlesen«;
  »Umbenennen …«/»Platz ändern …«, »Klick (Ton)«/»Tempo speichern«.
- **USB-Fenster auf DAU-Tauglichkeit geprüft.** Spaltenkopf und Scrollbalken in der
  Liste; neutrale Kopfzeile (»Interner Speicher — Kopie vom Pedal«); »Ganze Kopie ins
  Hauptfenster holen …« als Hauptknopf; »Liste neu lesen«/»USB neu verbinden«;
  »Im Finder zeigen«; dunkle Menüs mit »Fachwerkzeuge«; »Import abbrechen« nur während
  des Laufs; »Standardordner« mit Rückfrage; kürzerer Erklärtext und Rechtsklick-Menü.
- **Sichern/Schreiben/Setlists auf DAU-Tauglichkeit geprüft.** Einzel-Patch prüft
  wieder die `patch.xml`, die Sicherung läuft im Hintergrund; jede Schreibart merkt
  ihre letzte Sicherung für »Letzten Schreibvorgang zurückholen«; »Platz löschen«
  sagt, ob die Sicherung zurückgeholt werden kann. »Karte herausgeben« ist ein
  eigener Eintrag, »Sicherungen verwalten« heißt jetzt so. Die Setlists-Menüs
  trennen »Setlist als Datei sichern«, »Setlist laden und Patches vom Pedal holen«
  und das Untermenü »JamManager XT«; JamList-Fehler und Hinweise sind klar.
- **Cursor beim Patchwechsel.** Nach dem Wechsel steht der Abspiel-Cursor wieder auf 0,
  nicht auf der Position des vorigen Patches.
- **Überschrift ohne falsches Modell.** Solo XT und Solo HD legen beide den Ordner
  `JamManSoloXT` an; am Kartenaufbau sind sie nicht zu unterscheiden. Das Hauptfenster
  sagt deshalb »Speicherkarte des JamMan« statt »Solo XT«.
- **BPM bei langen Aufnahmen.** Die Liste kannte nur ganze Takte. Die BPM läßt sich jetzt
  direkt eintragen; der Vorschlag richtet sich nach der Nähe, nicht nach einer »üblichen
  Taktzahl«.
- **Übersetzungen.** »Zoom« und »Einstellungen« fehlten in allen sieben Übersetzungen;
  Begriffe wie Ende, Wiedergabe, Angleichen, Lücken entfernen und Lautstärke sind
  vereinheitlicht. Japanisch und Chinesisch benutzen durchgehend eigene Anführungszeichen.
- **Windows — auf einem Windows-Rechner noch nicht geprüft.** Drei Korrekturen an
  Selbstupdate und Setup: Batchdatei mit Umlaut-Pfad, kein sichtbares Konsolenfenster,
  Setup ohne Adminrechte (Code 5).

## 3.145.70 — 2026-12-06

- **Dateisystem-Prüfung: FAT32 wird auch unter Linux erkannt.** Linux nennt FAT32 in
  `stat -f -c %T` »msdos«; die Prüfung suchte nur nach »fat« und erklärte eine im Pedal
  formatierte Karte fälschlich für falsch (Meldung #5). Jetzt gelten »msdos«, »vfat«,
  »msdosfs« und alle »fat«-Namen als FAT; exFAT bleibt ausdrücklich ausgenommen.
- **Prüf- und Demo-Karten lösen keine Startsicherung mehr aus.** Ein Prüflauf sicherte die
  Demo-Karte in den echten Sicherungsordner und räumte dort die älteste Sicherung weg.
  Karten unter dem Temp-Verzeichnis werden jetzt nicht gesichert; Prüfläufe setzen
  `JAMMAN_PRUEFLAUF=1`.

## 3.145.69 — 2026-12-06

- **Größe und freier Platz der Karte werden richtig gemessen.** Am Mac standen dort
  falsche Zahlen: gelesen wurde die Zahl der 512-Byte-Einheiten vom Zeilenende statt der
  Bytes (bei einer 32-GB-Karte also »62 MB« statt 31,9 GB), und der freie Platz blieb
  immer leer, weil der Eintrag »Volume Free Space« heißt und nicht »Free Space«. Beides
  behoben und an zwei Karten gegen `diskutil` und `df` gegengeprüft: »Platz: 30,4 GB frei
  von 31,9 GB«.
- **Der Platz steht in der Kartenprüfung** — als Zeile im Selbsttest und, wenn weniger als
  fünf Prozent frei sind, als Warnung im Fenster. Sonst wäre die Korrektur unsichtbar, und
  wer eine fast volle Karte einsteckt, sähe den Grund nicht.

## 3.145.68 — 2026-12-05

- **Kartenprüfung.** Beim Öffnen einer Karte wird gemessen, was sich messen läßt:
  **Dateisystem** (das Pedal liest nur FAT — exFAT wird jetzt ausdrücklich gemeldet),
  **Clustergröße**, fehlende **Pflichtdateien** in einem Platz, Platznamen mit falscher
  Stellenzahl, unlesbare Einträge und Apple-Dateien. Abweichungen stehen dauerhaft als
  Hinweiszeile im Fenster (einmal je Datenträger zusätzlich als Meldung), und der
  Selbsttest gibt sie aus. Anlaß: Meldung #5 — eine Karte sah in Ordnung aus, das Pedal
  nahm trotzdem nichts an; eine im Pedal formatierte Karte ging.
- **Sprachlich:** »1 Pflichtdateien« heißt jetzt »Eine Pflichtdatei«.

## 3.145.67 — 2026-12-05

- **Update ohne Ziehen im Finder.** Wer das Werkzeug als App-Bündel benutzt, bekam die
  DMG bisher nur im Finder gezeigt und mußte die App selbst nach »Programme« ziehen. Jetzt
  hängt das Werkzeug die DMG **still** ein (`hdiutil attach -nobrowse`), kopiert die App
  mit `ditto` an ihren Platz, hängt die DMG wieder aus und **startet sich neu**. Scheitert
  das, öffnet sich wie bisher der Finder.
- **Selbsttest** prüft den Weg: eine kleine DMG wird gebaut, eingehängt, kopiert und wieder
  ausgehängt (macOS).

## 3.145.66 — 2026-12-05

- **Taktart im Tempo-Fenster.** Neben Takten steht jetzt die **Taktart** (Zähler/Nenner,
  z. B. 6/8). Angezeigt wird die Rechnung mit Taktart: »6/8 · 6 Schläge je Takt · 87,00 BPM«.
  Geschrieben wird die Taktart als `BeatsPerMeasure` — vorher blieb dort immer der Wert der
  Vorlage (4). Am Pedal-Patch »Peace Punchy 6/8« gegengeprüft: 4 Takte × 6 × 60 / 16,552 s
  = 87,0 BPM, genau der Wert im XML.
- **BPM beim Aufspielen.** Beim Anlegen eines Patches fragt das Werkzeug nach dem Tempo
  (Vorschlag aus der Länge, mit Bestätigung) und schreibt es in die `phrase.xml` — vorher
  erbte der neue Patch die BPM der Vorlage. Zusätzlich wird `BpmValidated` gesetzt.
- **Neue Phrasen-Kennung beim Aufspielen.** Bisher erbte der neue Patch die `<ID>` der
  Vorlage; zwei Patches trugen damit dieselbe Kennung. Jetzt bekommt jede neue Phrase eine
  eigene.
- **Grenze, gemessen (5.12.2026):** Der Vorschlag aus der Länge erkennt **nur Zweierpotenzen**
  (1, 2, 4, 8, 16 Takte) sicher — bei 3, 5, 6, 7, 9 bis 15 Takten ergibt dieselbe Länge ein
  anderes Tempo (3 Takte à 120 BPM = 2 Takte à 80 BPM). Der richtige Wert steht in der Liste,
  die Taktzahl läßt sich auch eintippen; geraten wird nicht.
- **Tempo aus der Länge berechnen.** Im Fenster »Beschreibung …« sitzt neben dem Tempo
  ein Knopf **»aus Länge …«**: er zeigt die Länge der Aufnahme und Vorschläge für übliche
  Taktzahlen (4, 8, 16 …) mit der jeweils errechneten BPM; daneben Felder für **Takte** und
  **Schläge je Takt**. Übernommen wird der Wert ins Tempo-Feld und beim Speichern als
  `BeatsPerMinute` geschrieben. Wunsch von thomaszieglerkri (Issue #5), weil das Pedal die
  LED nur im Takt blinken läßt, wenn die BPM stimmt.
- **Formel an einer echten Aufnahme geprüft:** 16,49632 s, 8 Takte, 4/4 → 116,3895 BPM;
  genau dieser Wert steht im XML der Karte (116,3895492554).
- **Selbsttest** prüft die Formel (8 Takte, 120 BPM, Länge 0, Vorschlagsliste).

## 3.145.65 — 2026-12-05

- **»Sicherungen verwalten« findet die Sicherungen wieder.** Der Knopf sah fest im
  Benutzerordner nach und meldete »keine Sicherungen«, obwohl auf der ausgelagerten
  Backup-Platte neun lagen. Er nimmt jetzt denselben Ort wie der Rest des Werkzeugs (der
  Finder-Alias wird aufgelöst) und nennt den durchsuchten Ordner in der Meldung.
- **Fortschrittsbalken mit Angaben.** Titel der Aufgabe, laufende Arbeit, Prozent,
  vergangene Zeit und Restzeit-Schätzung statt nur »einen Moment …«.
- **»Schließen« wieder sichtbar.** Das Fenster »Sicherungen aufräumen« ist 780×620 und
  veränderbar; der Knopf sitzt fest am unteren Rand.
- **Klarere Meldung beim Auswerfen.** Lag ein Ordner auf dem Rechner (eine Kopie) statt
  einer Karte im Leser, stand dort »kein Ordner JamManSoloXT« — obwohl der Ordner genau so
  hieß. Jetzt wird unterschieden: »… liegt auf dem Rechner — eine Kopie, keine Karte im
  Leser. Nichts ausgeworfen.« bzw. »Der Datenträger … ist keine JamMan-Karte …«. Und die
  Meldung erscheint als **Hinweis**, nicht als Fehler.

## 3.145.64 — 2026-12-05

- **Alle neuen Texte erscheinen jetzt in jeder Sprache.** Die Texte der neuen
  Funktionen (Sicherung zurückholen, Fortschritt, Stop, Warnungen) standen in einem
  Zusatzblock **hinter** der Startweiche des Programms. Beim Start wurde er nie
  ausgeführt — die Knöpfe blieben in allen Fremdsprachen deutsch. Der Block steht
  jetzt davor; die Textprüfung meldet künftig jede Anweisung hinter der Startweiche.

## 3.145.63 — 2026-12-05

- **Auswerfen nur noch für die JamMan-Karte.** »Karte auswerfen« hängt den ganzen
  Datenträger aus (`diskutil eject`). Wurde ein Ordner auf einer anderen Platte als
  »Karte« geöffnet, verschwand diese Platte aus dem Finder. Jetzt wird **nur** ein
  Datenträger mit dem Ordner `JamManSoloXT` ausgeworfen — und zwar in **beiden** Wegen,
  im Fenster und in der Befehlszeile; vorher fragt das Fenster nach.

## 3.145.62 — 2026-12-05

- **Ganze Sicherungen zurückholen.** Neuer Knopf im Fenster »Pedal über USB«: er zeigt alle
  vollständigen Sicherungen mit Datum und Anzahl der Patches, dann die **Titelliste** der
  gewählten Sicherung (scrollbar) mit einem `+` vor Plätzen, die auf der Karte fehlen und neu
  angelegt werden. Vorher wird der jetzige Stand automatisch gesichert.
- **Warnung bei älterer Sicherung.** Beim Zurücknehmen eines einzelnen Patches kann eine
  ältere Aufnahme die neuere überschreiben; das Werkzeug fragt jetzt ausdrücklich nach.
- **Ton-Import sichtbar.** Eigenes Fortschrittsfenster mit Fortschritt **innerhalb** jeder
  Aufnahme, übertragener Menge und Zeitschätzung (»noch etwa 12 min«). Ein **Stop**-Knopf
  bricht sauber ab und meldet, wieviele Patches geholt wurden; das Schließen des Fensters
  fragt nach.
- **Arbeitskopie benannt.** Die Statuszeile zeigt »Kopie: 33 Patches, 33 mit Ton, 1,3 GB«.
- **Zielprüfung.** Ist der Abholort nicht erreichbar (nicht angeschlossene Platte), sagt das
  Werkzeug das und weicht auf einen vorhandenen Ordner aus.
- **Keine toten Plätze.** Beim Schreiben aufs Pedal wird geprüft, ob der Ordner ein Patch ist
  (`patch.xml`); fehlt sie, kommt eine Rückfrage. Beim Löschen kann vorher gesichert werden.
- **Selbsttest erweitert** um Zielprüfung, Liste der vollständigen Sicherungen und Stand der
  Arbeitskopie.

## 3.145.61 — 2026-12-04

- **JamMan Stereo: 99 Plätze je Speicher.** Der Stereo nimmt 99 Patches intern und 99 auf
  der Karte — nicht 200. Das Werkzeug richtet sich jetzt nach dem Gerät: Stereo 99,
  Solo XT und Solo HD 200. Beim Aufspielen kommt oberhalb der Grenze eine klare Meldung.
  (Gemeldet und nachgezählt von thomaszieglerkri, Meldung #5.)
- **JamMan Stereo: eigenes Dateiformat.** Die Stereo-Dateien tragen `SettingsVersion 1`,
  `AudioVersion 1` und ein `OriginID`; die Vorlagen schreiben das jetzt für den Stereo.
  Für Solo XT und Solo HD bleibt es beim bisherigen Format (so hat das Pedal den Testpatch
  angenommen). Ob der Stereo damit einen von Hand geschriebenen Patch annimmt, ist offen —
  der nächste Test beim Melder zeigt es.
- **Windows 11 geprüft.** In einer virtuellen Maschine mit Microsofts Evaluierungsabbild
  (Build 22621, x64) läuft der Selbsttest durch: Python 3.12, Tk 8.6, Tonprüfungen ohne
  Befund. Der Pedalbetrieb über USB ist dort nicht geprüft.

## 3.145.60 — 2026-12-04

- **Abgeschnittene Tonspuren werden erkannt.** Ein Loop kann kürzer sein, als sein Dateikopf
  behauptet; die bisherige Anzeige nannte dann die Länge aus dem Kopf und merkte nichts.
  Jetzt vergleicht das Werkzeug den Kopf mit der wirklichen Dateigröße und zeigt in der Liste,
  im Fenster und im Selbsttest: »Tonspur unvollständig: … von … Bytes — sie bricht beim
  Abspielen ab«.
- **Der Selbsttest zählt auch Kartenbefunde.** Bisher meldete er »keine Befunde«, auch wenn
  auf der Karte ein Loop abbrach. Jetzt zählt er sie mit und gibt Rückgabe 1.
- **Neuer Patch wahlweise am Ende.** Beim Aufspielen fragt das Werkzeug einmal, ob der neue
  Patch in die **erste freie Lücke** oder **ans Ende** (höchste Nummer + 1) soll; die Antwort
  wird gemerkt. Befehlszeile: `--am-ende`; über 200 Plätze kommt eine Meldung. Vorhandene
  Patches werden nie umbenannt. Am Pedal geprüft: ein so angelegter Patch wird übernommen
  und bleibt vollständig.
- **Der Selbsttest meldet sein Ergebnis** und gibt 0/1 zurück.
- **Solo HD:** die Belegtabelle nennt nur noch das Belegte (Lesen und Schreiben auf der Karte).

## 3.145.59 — 2026-12-04

- **Neuer Patch wahlweise am Ende.** Beim Aufspielen fragt das Werkzeug einmal, ob der neue
  Patch in die **erste freie Lücke** oder **ans Ende** (höchste Nummer + 1) gelegt werden soll;
  die Antwort wird gemerkt. Über die Befehlszeile: `--am-ende`. Bisher wurde immer die erste
  Lücke gefüllt — auf einer Karte mit Lücken stand der neue Patch dadurch mitten in der Liste.
  Ans Ende geht nur bis 200 belegte Plätze; darüber kommt eine klare Meldung.
  (**Vorhandene Patches werden nie umbenannt.**)
- **Der Selbsttest zählt seine Befunde.** Er druckte die Tonprüfung nur und meldete am Ende
  keinen Befund; jetzt nennt er das Ergebnis und gibt einen Rückgabewert (0 = grün,
  1 = Befund). Ein Lauf mit gedrucktem „FEHLER" kann damit nicht mehr als bestanden gelten.
- **Solo HD: Gerätestand offen.** Die Belegtabelle nennt für den Solo HD nur noch das Belegte
  (Lesen und Schreiben auf der Karte) und nicht mehr „geprüft wie Solo XT".

## 3.145.58 — 2026-12-03

- **Die Auslagerung des Sicherungsordners gilt auf jedem System.** Bisher folgte das Werkzeug
  nur einem Finder-Alias (macOS). Jetzt wird auch eine **symbolische Verknüpfung** aufgelöst —
  das funktioniert auf macOS, Linux und Windows.
- **Die Befehlszeile sichert am richtigen Ort.** `--ziel` und `--sicherung` hatten den festen
  Pfad als Vorgabe; die Bildprüfung startete das Werkzeug damit und legte wieder einen lokalen
  Sicherungsordner an. Beide Vorgaben folgen jetzt der Auslagerung.
- **Der Selbsttest prüft die Auslagerung** (Verknüpfung, Alias, keine Auslagerung, fehlendes
  Ziel) — in jeder Stufe, in allen acht Sprachen.
- **Die Weblate-Regeln laufen in der Gesamtprüfung mit** (29 Prüfungen, ohne Docker).
- **Holen öffnet die Kopie selbst.** „Ins Hauptfenster holen …" holt und zeigt sofort; die
  zweite Fragezeile entfällt. Daneben „Im Dateimanager zeigen" (gesperrt bis etwas geholt
  wurde). Geholte Kopien stehen in Platzreihenfolge.
- **„Sicherungsordner" setzt das Ziel in einem Klick** — mit Bestätigung in der Kopfzeile.
  Ein zweiter Klick auf „Pedal über USB" holt das Fenster wieder nach vorn (es verlor den
  Vordergrund, damit man die Kopie sieht).
- **USB-Fenster: Knöpfe, die wirklich klicken.** Die zwei Handlungen sind gewöhnliche Knöpfe;
  die runden Flächen trugen ihre Beschriftung in `_text`, die Sperrliste las `cget("text")`
  und sperrte sie während der ganzen Übertragung.
- **Firmware-Tausch: Reset vorgeschrieben.** Vor und nach dem Schreiben weist das Werkzeug auf
  Aus-/Einschalten und das Zurücksetzen auf die Werkseinstellungen hin (Tastenweg im Text);
  beide READMEs haben einen eigenen Abschnitt dazu.
- **Selbsttest: USB-Hilfen und Auslagerung.** Drei Prüfungen für Ziel auflösen,
  Dateimanager-Sicherheit und Kopie erkennen; die vier Wege des Sicherungsordners je Stufe.
- **Selbsttest unter Windows ohne sichtbares Fenster.** Die Bedienprüfung stützte sich auf
  `winfo_ismapped()` und `winfo_width()` — in einer SSH-Sitzung beides falsch. Jetzt zählt der
  Bedarf (`winfo_reqwidth()`), und die Wellenform wird geprüft (15 Klicks statt 0).
- **Pfeiltasten-Test wiederholbar.** Das Ereignis ging an die Liste; unter Windows kommt es
  dort nicht an (gemessen: Fenster 1,0075 · Liste 1,0). Jetzt Generator am Fenster, Liste als
  Rückfall, Zustellung sofort, Bremse zurückgesetzt — 5 von 5 Läufen ohne Hinweis.

## 3.145.57 — 2026-12-03

- **Sicherungen landen dort, wo der Alias hinzeigt.** Wer seinen Sicherungsordner ausgelagert
  hat (Ordner `JamMan-Sicherung` plus Finder-Alias `JamMan-Sicherung Alias`), sichert jetzt auf
  die ausgelagerte Platte statt daneben. Ist die Platte nicht eingebunden, wird wie bisher
  lokal gesichert — es geht nichts verloren.
- **Der Selbsttest läßt den Sicherungsordner in Ruhe.** Er sicherte bisher in den echten
  Ordner und hinterließ dort hunderte Kopien der Demo-Karte; jetzt arbeitet er in einem
  Wegwerfordner und räumt auf.
- **Kopien der Demo-Karte werden erkannt.** `aufraeumen --ziel <ordner> --schreiben` findet
  Sicherungen, die nur Demo-Daten enthalten, und entfernt sie — echte Sicherungen bleiben.

## 3.145.56 — 2026-12-03

- **Der Selbsttest endet ruhig.** Bisher erschien nach einem grünen Lauf eine Reihe von
  Meldungen („main thread is not in main loop"), weil beim Beenden Anzeige-Variablen
  abgeräumt werden, nachdem die Anzeige schon geschlossen ist. Das war kein Fehler, aber
  unschön — jetzt bleibt es aus.

## 3.145.55 — 2026-12-03

- **Leertaste** spielt ab der Cursorstelle; nochmal hält an; **Doppeldruck** springt an den
  Anfang und hält an.
- **Maus in der Wellenform:** Einzelklick setzt den Cursor und hält an, **Doppelklick** spielt
  ab dort.
- **Breiten-Zoom** für lange Patches: Knöpfe `−` / `+` / `Alles` neben „Springen", Stufe
  wird angezeigt (1× bis 64×). Der Klick trifft auch im Zoom die Stelle genau.
- **Pfeiltasten** richten sich nach der Anzeige: ein Druck ist eine halbe Bildspalte
  (bei 1× rund 0,02 s, bei 64× 0,2 ms); gehalten wird stufenweise schneller.
- Das **Mausrad** ist standardmäßig aus (`JAMMAN_MAUSRAD=1` schaltet es ein).

## 3.145.54 — 2026-12-03

- **Der Cursor verschwindet nicht mehr beim Springen.** Bei jedem Sprung wurde die ganze
  Wellenform gelöscht und neu gezeichnet — der rote Strich entstand erst danach. Jetzt bleibt
  die Wellenform stehen und nur der Strich wandert (fehlt er, wird er angelegt).

## 3.145.53 — 2026-12-03

- **Mausrad im Ton ist standardmäßig aus** — die Bewegung war nicht ruhig genug. Wer es
  will: Umgebungsvariable `JAMMAN_MAUSRAD=1`. Bedienung bleibt über Ziehen, `←`/`→` und die
  vier Knöpfe.
- Beim Springen wird die Wellenform **vollständig** neu gezeichnet (1,8 ms) — damit kann der
  Cursorstrich nicht mehr veralten und verschwinden.

## 3.145.52 — 2026-12-03

- **Im Ton scrubben:** Mausrad und Ziehen in der Spur schieben den Cursor durch das Stück,
  `←`/`→` springen in Viertelsekunden (mit Umschalt 5 s), vier Knöpfe für große Sprünge.
  Der Ton ruht beim Bewegen und setzt 350 ms nach dem letzten Schritt ein.
- **Mausrad:** Tk 9 auf macOS meldet Scrollen als `<TouchpadScroll>` — nicht als
  `<MouseWheel>`. Erst diese Bindung macht das Rad benutzbar (gemessen: 954 Ereignisse).
- Der Cursor flackert nicht mehr: Beim Springen wird nur die Marke verschoben, nicht das
  ganze Bild neu gezeichnet.

## 3.145.51 — 2026-12-03

- Der **Selbsttest mißt die Ladezeit** der Wellenform: kalt und warm, auf dem Datenträger, auf
  dem gearbeitet wird. Ist er langsam, steht dort ein Hinweis.
- Der Selbsttest prüft außerdem, ob die **Tasten** der neuen Funktionen am Fenster hängen
  (Leertaste, `+`/`-`, `←`/`→`, `Home`/`End`).
- Die Welle wird je Bildpunkt zusammengefaßt (größter Ausschlag), damit das Rollen bei jedem
  Zoom gleich schnell bleibt.

## 3.145.50 — 2026-12-03

- **Puffer für Wellenformen:** Jede Welle wird einmal geholt und behalten. Beim zweiten
  Anwählen kostet sie nichts mehr. Gemessen auf einem USB-Stick (kalt 2,62 s, warm 0,000 s).
- **Zweistufig:** Beim Anwählen erscheint sofort die grobe Welle, die feine (3600 Werte für
  den Zoom) wird im Hintergrund nachgeladen — das Fenster blockiert nicht.

## 3.145.49 — 2026-12-03

- Die neuen Selbsttest-Zeilen (Wellenform: Zoom und Rollen) sind in allen acht Sprachen
  übersetzt.
- Die Fensterbilder für die Seite sind im Abend-Farbsatz neu aufgenommen — sie zeigen den
  Stand dieser Fassung (Leertaste, Zoom-Hinweis).

## 3.145.48 — 2026-12-03

- **Leertaste** startet den gewählten Patch und hält ihn wieder an — überall im Fenster,
  aber nicht in Eingabefeldern.
- **Wellenform:** Mausrad zoomt (Umschalt + Mausrad rollt), `←`/`→` rollt, `+`/`-` zoomt,
  `Home`/`End` springt an Anfang und Ende. Der Klick trifft auch im Zoom die richtige Stelle,
  die Marke bleibt sichtbar.
- Der **Selbsttest** prüft das Rechnen von Zoom und Rollen in vier Stufen.

## 3.145.47 — 2026-12-03

- Der Bau prüft sich jetzt selbst: zehn Einzeltests für die Helfer (Fassung, Werkzeugsuche,
  Pfad-Auflösung, Sprachwahl), die sieben Tonprüfungen mit ffmpeg/ffprobe und eine Testkarte
  mit zwei Patches. Schlägt etwas fehl, wird die Fassung nicht ausgeliefert.
- Der Homebrew-Eintrag wird beim Veröffentlichen selbst fortgeschrieben; `brew install` geht
  damit sofort nach jeder Fassung.

# Changelog

## 3.145.46 — 2026-12-02

### Windows: Selbsttest brach an einem Minuszeichen ab

Gegenprobe zu 3.145.45 auf Julius' Windows-Rechner, mit geleertem PATH:

```
  Audiotest abgebrochen: 'charmap' codec can't encode character '\u2212'
  Ergebnis: FEHLER gefunden
```

**Ursache:** Die Windows-Konsole schreibt in **cp1252**. Das Zeichen **U+2212** (−, das
typografische Minus in »Ziel −1,000«) und jede japanische oder chinesische Zeile lassen sich
darin nicht kodieren — Python bricht dann mitten im Lauf ab.

**Behoben:**
1. Alle 49 U+2212 durch den normalen Bindestrich ersetzt.
2. Die Ausgabe wird beim Start auf **UTF-8 mit `errors="replace"`** gestellt — damit kommen
   auch japanische und chinesische Zeilen durch, ohne das Programm zu beenden.

**Gegengeprüft auf allen drei Systemen** — gleicher Lauf, PATH absichtlich ohne
ffmpeg-Verzeichnis:

| System | PATH | Ergebnis |
|---|---|---|
| macOS | `/usr/bin:/bin:/usr/sbin:/sbin` | alles in Ordnung (7/7 Tonprüfungen) |
| Linux | `/bin` (ffmpeg liegt in `/usr/bin`) | 7/7 Tonprüfungen, nur das Fenster scheitert ohne Bildschirm |
| Windows | `C:\Windows\System32;C:\Windows` | 7/7 Tonprüfungen, kein Abbruch |

## 3.145.45 — 2026-12-02

### Der Selbsttest fand ffprobe nicht (vom Finder gestartet)

Julius' Ausgabe des Funktionstests:

```
  Audiotest abgebrochen: [Errno 2] No such file or directory: 'ffprobe'
  Ergebnis: FEHLER gefunden
```

**Ursache, gemessen:** `ffprobe` und `ffmpeg` liegen in `/usr/local/bin`. Eine vom **Finder**
gestartete App hat aber nur `/usr/bin:/bin:/usr/sbin:/sbin` im PATH. Das Werkzeug *suchte*
richtig (`werkzeug_pfad` prüft auch `/usr/local/bin` und `/opt/homebrew/bin`) — rief die
gefundene Stelle dann aber nicht auf, sondern nur den blanken Namen `ffprobe`.

**Behoben:** Beide Aufrufe benutzen jetzt den gefundenen Pfad. Gegengeprobe mit genau dem
PATH einer Finder-App:

```
env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin python3 .jamman/jamman.py funktionstest
  MP3 lesen:  3.000 s (soll 3,000)   ok
  Teilen:     2 Teile, Zusammensetzung byte-gleich, Naht 1028 LSB   ok
  Ergebnis: alles in Ordnung
```

Vorher brach derselbe Lauf an dieser Stelle ab.

## 3.145.44 — 2026-12-02

### Update-Prüfung scheiterte an fehlenden Zertifikaten

Julius' Bildschirmfoto zeigte:

```
Das Laden der neuen Fassung ist gescheitert:
<urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed:
 unable to get local issuer certificate (_ssl.c:1147)>
```

**Ursache, gemessen:** Sein Python stammt von python.org
(`/Library/Frameworks/Python.framework/…/python3`, 3.15.2, Tk 9.0) und bringt **keine
CA-Liste** mit — die legt erst „Install Certificates.command" nach. Dieselbe Abfrage mit
`SSL_CERT_FILE=/etc/ssl/cert.pem` ging durch.

**Behoben:** Das Werkzeug setzt beim Start `SSL_CERT_FILE` auf eine vorhandene CA-Liste
(`/etc/ssl/cert.pem`), wenn keine gesetzt ist oder die gesetzte ins Leere zeigt. Damit
arbeiten Update-Prüfung und Download auch mit einem Python ohne eigene Zertifikate.

**Zweiter Fehler in derselben Meldung:** Sie begann mit »Diese Installation liegt in einem
App-Bündel. macOS erlaubt das Ersetzen der Programmdateien darin nicht.« — auch dann, wenn in
Wahrheit das Zertifikat fehlte. Das schickte auf die falsche Fährte. Jetzt steht der wahre
Grund oben, die Bündel-Erklärung nur dort, wo sie zutrifft.

## 3.145.43 — 2026-12-02

### Sicherungen aufräumen — mit Zahlen, ohne Löschen auf Verdacht

Julius: **»mein jamman backup ordner ist extrem groß geworden«**. Gemessen in seinem Ordner:

| Art | Anzahl | Größe |
|---|---|---|
| `Sicherung_…_vor_…` (automatisch, je ~200 MB) | **264** | **53,2 GB** |
| `JamManSicherung_…` (ausdrücklich angelegt) | 6 | 4,7 GB |
| `Umbenennung_…`, `Einstellungen_…`, `Pegelprotokoll_…` | 291 | < 0,1 GB |

Neu: `aufraeumen` — hält die neuesten N und sagt vorher, was weggeht:

```
jamman.py aufraeumen --ziel "…/JamMan-Sicherung" --behalten 20
```

```
  Gefunden: 264 Sicherungen
  Behalten: 20 (die neuesten)
  Löschen: 244 Sicherungen, zusammen 49.1 GB
  Trockenlauf — nichts gelöscht. Mit --schreiben ausführen.
```

**Regeln:** Es werden nur Ordner angefaßt, deren Name mit der Art beginnt (Vorgabe
»Sicherung«). **`JamManSicherung_…` bleibt unberührt** — das sind die ausdrücklichen
Sicherungen. Verknüpfungen werden nie angefaßt. Ohne `--schreiben` passiert nichts.

Dazu: die Anleitung in der DMG nennt jetzt **zuerst** den Weg ohne Administratorrechte, und
das `.pkg` trägt den Hinweis, daß das Apple-Installationsprogramm als root läuft und die App
danach an das Benutzerkonto übergeben wird.

## 3.145.42 — 2026-12-02

### Sicherungsziel darf ein Alias oder eine Verknüpfung sein — auf allen Systemen

Julius: **»mein jamman backup ordner ist extrem groß geworden, ich habe ihn ausgelagert und ein
alias erzeugt, kann die app damit umgehen«** — und **»für alle plattformen!«**.

**Die Antwort war: nein.** Ein Finder-Alias ist keine Verknüpfung im Sinne des Dateisystems,
sondern eine eigene **Datei** (Kennung `book….mark`). Python hätte sie als *Datei* behandelt und
daneben geschrieben statt hinein. Gemessen:

```
ist Ordner? False · ist Datei? True · ist Link? False
```

Jetzt löst das Werkzeug das Ziel selbst auf, **vor** dem Sichern:

| System | was aufgelöst wird | Weg |
|---|---|---|
| macOS | **Finder-Alias** und symbolischer Link | CoreFoundation über `ctypes` — kein Zusatzprogramm, kein Finder-Zugriff |
| Linux | symbolischer Link | `os.path.realpath` |
| Windows | **`.lnk`-Verknüpfung** und symbolischer Link | Shell über PowerShell |

Es sagt dabei, was es gefunden hat: »Finder-Alias zeigt auf: /Volumes/…«. Ist das Ziel kein
Ordner, kommt eine klare Meldung statt eines Schreibversuchs.

**Geprüft auf drei Rechnern:**

| Fall | macOS | Linux | Windows |
|---|---|---|---|
| Ordner | ✓ | ✓ | ✓ |
| Verknüpfung | Finder-Alias ✓ · Symlink ✓ | Symlink ✓ | `.lnk` ✓ |
| kaputte Verknüpfung | — | unverändert, kein Absturz ✓ | — |
| Datei statt Ordner | ✓ | ✓ | ✓ |

## 3.145.41 — 2026-12-02

### Die Aktualisierung im App-Bündel holt die neue Fassung jetzt selbst

Julius zeigte die Meldung aus 3.145.34: **»Diese Installation liegt in einem App-Bündel. macOS
erlaubt das Ersetzen der Programmdateien darin nicht. So geht es: … herunterladen …«**

Der Riegel war richtig, aber er half nicht — er schickte den Nutzer auf eine Webseite. Jetzt
lädt das Werkzeug die neue Fassung **selbst** nach `~/Downloads` und **öffnet sie im Finder**:

```
  0 %  Neue Fassung wird geladen …
 60 %  Im Finder öffnen …
```

Meldung danach: »Die neue Fassung 3.145.41 liegt in ›Downloads‹ und ist im Finder geöffnet.
Ziehen Sie ›JamMan Card Tool‹ in den Ordner ›Programme‹ und bestätigen Sie das Ersetzen.«

**Geprüft** an einer Kopie im App-Bündel: Datei geladen (2.066.941 Bytes), im Finder geöffnet,
Meldung richtig. Dabei fiel ein Fehler auf: der Tag hieß intern `3.145.40`, im Download-Pfad
braucht GitHub `v3.145.40` — der erste Versuch endete mit **HTTP 404**. Behoben und erneut
gemessen.

Scheitert das Laden (kein Netz, Datei zu klein), bleibt der Hinweis mit der Webadresse.

## 3.145.40 — 2026-12-02

### Der Selbsttest-Dialog sagt jetzt, was er tut — und bietet zwei Wege

Julius: **»der prüfen dialog ist zu undifferenziert, sagt nicht wieviel speicher es braucht und
was es tut, option einfach/mit audio. und löscht der test temp automatisch«**.

Der Dialog nennt jetzt:

- **was geprüft wird** — Einfach: Fenster bauen, jeden Knopf drücken, Dateibefehle auf einer
  Testkarte. Mit Audiotest: zusätzlich sieben Messungen an selbst erzeugten Tönen.
- **wieviel Platz** — höchstens 10 MB im temporären Ordner, danach geleert.
- **daß Karten und Dateien unberührt bleiben**.
- **wie lange es dauert** — einfach etwa 5 Sekunden, mit Audiotest etwa 10 Sekunden.

Zwei Knöpfe statt Ja/Nein: **Einfach (ohne Audio)** und **Mit Audiotest (genauer)**, dazu
Abbrechen. Auf der Kommandozeile entspricht das `funktionstest --ohne-audio`.

**Gemessen** (nicht geschätzt):

| Lauf | Platz im Temp | Dauer | Reste danach |
|---|---|---|---|
| Einfach | **0,2 MB** | 3,6 s | **0** |
| Mit Audiotest | **9,9 MB** | 4,3 s | **0** |

**Zum Aufräumen:** Der Test löscht seine temporären Dateien selbst — nach beiden Läufen blieb
nichts zurück. Gefunden hatte ich 109 alte Ordner mit 8,4 GB: die stammten aus früheren
Läufen und älteren Prüfskripten, nicht aus dem heutigen Weg. Sie sind entfernt.

## 3.145.39 — 2026-12-02

### Sprachliste in Anleitung und Paket richtiggestellt

Julius: **»bei den sprachen auf der site fehlt portugiesisch«**. Aufgeführt waren fünf
Sprachen (Deutsch, Englisch, Französisch, Spanisch, Chinesisch); das Werkzeug hat **acht**.
Es fehlten Portugiesisch, Italienisch und Japanisch — auf der Werkzeugseite, in der englischen
Fassung, in beiden READMEs und auf der GitHub-Pages-Seite.

Alle fünf Stellen berichtigt. **Neue Prüfregel** in `werkzeuge/seiten_pruefen.py`: jede
Sprache aus `SPRACHEN` muß auf der Seite genannt sein — in der Sprache der Seite. Die alte
Regel suchte nur Wendungen wie »fünf Sprachen« und konnte eine Aufzählung nicht prüfen.
Gegenprobe: mit der alten Aufzählung schlägt die Regel an und nennt die fehlenden Sprachen.

## 3.145.38 — 2026-12-02

### Bau-Automat: dem ZIP-Schritt fehlte der Checkout

Der Auftrag »Paket an die Veröffentlichung hängen« hatte **kein** `actions/checkout` — er sah
nur die heruntergeladenen Pakete. Der ZIP-Schritt braucht aber die Quelldateien und scheiterte
deshalb bei jedem Bau mit `cp: cannot stat 'pyserial-nachinstallieren.bat'`. Jetzt steht der
Checkout davor.

Inhalt der App unverändert gegenüber 3.145.37.

## 3.145.37 — 2026-12-02

### Bau-Automat: PKG-Prüfung um eine Ebene zu tief

Nach dem Fix in 3.145.36 blieb der macOS-Auftrag rot: Die Prüfung sah
`Payload/JamMan Card Tool/JamMan Card Tool.app/…` — der Payload des PKG hat aber **keine**
Zwischenebene (`Payload/JamMan Card Tool.app/…`, durch Auspacken gemessen). Beide Zeilen
zeigen jetzt auf den richtigen Pfad; lokal gegen die gebauten Pakete geprüft.

Inhalt der App unverändert gegenüber 3.145.36 (Audiotest im Selbsttest).

## 3.145.36 — 2026-12-02

### Der Audiotest steht im Selbsttest

Julius: **»wo ist der knopf für den audiotest, der gehört zum selbsttest«** und **»im
selbsttest dialog«**.

Der Knopf **Selbsttest …** zeigt jetzt zusätzlich einen Abschnitt **AUDIO** — gemessen an
selbst erzeugten Dateien, ohne Karte und ohne Pedal:

```
AUDIO — geprüft an selbst erzeugten Dateien
  Dauer lesen:      3.000 s · 44100 Hz · 2 Kanäle · 16 Bit   ok
  Schneiden:        1.000 s, Inhalt identisch   ok
  Normieren:        Spitze -1.000 dBFS (Ziel −1,000)   ok
  Kürzen:           5.000 s, Ende auf 0   ok
  Umwandeln:        48000 → 44100 Hz, 2.000 s   ok
  MP3 lesen:        3.000 s (soll 3,000)   ok
  Teilen:           2 Teile, Zusammensetzung byte-gleich, Naht 1028 LSB   ok

  Ergebnis: alles in Ordnung
```

Kein eigener Knopf: der Test gehört zum Selbsttest, wie gewünscht.

### Die Bau-Automaten waren rot

Die Prüfung im Bau-Auftrag sah `.jamman` **oben im DMG** — seit dem selbsttragenden Bündel
liegt es unter `JamMan Card Tool.app/Contents/Resources/programm/.jamman/`. Deshalb scheiterte
der macOS-Auftrag bei **jedem** Bau, und der Schritt »Paket an die Veröffentlichung hängen«
wurde übersprungen. Jetzt zeigen beide Prüfungen (DMG und PKG) ins Bündel.

## 3.145.35 — 2026-12-02

### Übersetzungen der Bündel-Meldung

Die zwei neuen Sätze aus 3.145.34 (»Diese Installation liegt in einem App-Bündel …« und
»So geht es: …«) standen nur auf Deutsch; `texte_pruefen.py` hat sie angemahnt. Jetzt in
allen sieben Katalogen.

## 3.145.34 — 2026-12-02

### Selbstaktualisierung scheiterte mit »Is a directory«

Meldung: **»Die Programmdateien lassen sich hier nicht ersetzen: [Errno 21] Is a directory:
'/Applications/JamMan Card Tool.app/Contents/Resources/programm/'«**.

**Ursache:** Das Paket enthält einen Eintrag für seinen oberen Ordner (`jamman-card-tool/`).
Nach dem Abschneiden blieb ein **leerer Name** übrig, und der wurde als Zieldatei benutzt —
geschrieben werden sollte also auf den Programmordner selbst. Betroffen waren **zwei**
Schleifen (Sicherung und Ersetzen); beide überspringen leere Namen jetzt.

**Zusätzlich:** In einem **App-Bündel** ersetzt das Werkzeug seine Dateien gar nicht mehr —
macOS verbietet das Schreiben hinein. Statt einer kryptischen Meldung kommt jetzt der
Hinweis, die neue Fassung wie gewohnt zu installieren.

**Geprüft:**
- Selbstaktualisierung in einem normalen Ordner: 3.100.0 → 3.145.33, **31 Dateien** ersetzt.
- Dieselbe Aktualisierung aus einem App-Bündel: **verweigert** mit klarem Text, Datei
  unverändert (Fassung bleibt 3.100.0).

## 3.145.33 — 2026-12-02

### Übersetzungen der neuen Meldungen

Die beiden Meldungen aus 3.145.32 (»Schnitt auf die verlangte Länge gelegt« und »Teil wäre zu
lang — er wird geteilt«) standen nur auf Deutsch; `werkzeuge/texte_pruefen.py` hat sie
angemahnt. Jetzt in allen sieben Katalogen (en, fr, es, zh, it, pt, ja).

Keine Änderung am Klang oder an der Teilung.

## 3.145.32 — 2026-12-02

### Audiokern auf drei Plattformen gemessen — zwei Fehler behoben

Julius: **»teste komplett alle audiofunktionen, das ist das kernstück der app und muss auf
allen plattformen einwandfrei funktionieren«** und **»prüfe alles präzise und behebe alle
fehler«**.

Neu: `werkzeuge/audio_pruefung.py` — **39 Prüfungen** in zehn Gruppen, nur mit der
Standardbibliothek. Ergebnis auf **allen drei** Systemen gleich: 37 von 39 bestanden, zwei
Fehler. Beide sind jetzt behoben.

**Fehler 1: `--laenge` wurde übergangen.** Angekündigt war »2 × etwa 10:00«, geliefert wurden
2 × 6:00. Grund: Die Suche nach einer Pause setzte selbst »rechnerische« Schnittpunkte
(gleichmäßig), und der Rückfall griff deshalb nie. Jetzt werden rechnerische Punkte durch die
verlangte Länge ersetzt — gefundene Pausen bleiben erhalten.

**Fehler 2: Eine Pause hinter der Grenze führte zum Abbruch.** Angesagt war »Teil 1 wäre
10.3 min – er wird auf 9:59 gekürzt«, gekürzt wurde nichts; das Werkzeug brach ab und legte
**nichts** an. Jetzt wird ein zu langer Teil an der Grenze **geteilt** — kein Ton geht
verloren, kein Teil ist zu lang.

### Das Prüfverfahren steht in jeder Fassung im Info-Feld

`--version` nennt jetzt, was vor dieser Fassung geprüft wurde:

```
Geprüft vor dieser Fassung:
  · 39 Audioprüfungen (werkzeuge/audio_pruefung.py) auf macOS, Ubuntu und Windows
    Lesen · Umwandeln · Schneiden (sample-genau) · Teilen (Naht byte-gleich)
    Pegel · Kürzen · Rückwärts · FLAC/MP3/OGG · Karte · Befehlszeile
  · 23 Ablaufprüfungen · 8 Fensterprüfungen in acht Sprachen
  · Übertragung über USB ins Pedal, byte-gleich, Inhalt zurückgelesen
```

**Gemessen** (Auszug, alle drei Systeme): Zusammensetzung geteilter Dateien byte-gleich
(Abweichung 0 bei 127.008.000 Bytes) · Naht ein normaler Wellenschritt (1028 gegen 1029 LSB)
· Normieren −1,000 dBFS · +6 dB Faktor 1,995 · Begrenzung 0,00 dBFS · Kürzen 599,000 s ·
Rückwärts 0 LSB · FLAC/MP3/OGG als 44,1 kHz/16 Bit importiert.

**Über USB ins Pedal** (`werkzeuge/audio_pruefung_usb.py`): 8 Prüfungen, 8 bestanden —
kleine und große Datei byte-gleich zurückgelesen (8 MB bei 1,32 MB/s), Testpatch danach
gelöscht, Pedal unverändert (19 Plätze).

## 3.145.31 — 2026-12-02

### 1. USB-Fehler endgültig behoben: das Werkzeug schreibt nie ins App-Bündel

Julius: **»du musst aufmerksamer arbeiten, der selbe fehler, unterbinde das«** — berechtigt.

Die Umräumung alter Ablagen lief, sobald der Programmordner nicht `.jamman` hieß, und
verschob Dateien **innerhalb des App-Bündels**. macOS verbietet das (App-Verwaltungsschutz),
darum `[Errno 13] Permission denied` und die Meldung »USB-Modul fehlt«.

Jetzt gilt: **keine Umräumung, wenn der Pfad in einem `.app/Contents/` liegt** — und auch
nicht, wenn der Ordner nicht beschreibbar ist. Ein fertig installiertes Bündel wird nie
verändert. Geprüft: Bündel kopiert, gestartet, kein Eintrag angelegt.

### 2. Kopfzeile ist jetzt DASSELBE WIDGET wie die Liste

Julius: **»finde ultimative lösung für versatz in japanisch«**.

Ein Label und eine Listbox zeichnen Text unterschiedlich (Einzug, Schriftauflösung) — wie oft
ich es auch berechne. Die Kopfzeile ist jetzt eine **Listbox mit einer Zeile**, gefüllt mit
derselben Punkte-Zeile wie die Daten. Damit zeichnen beide dieselbe Zeichenkette mit
demselben Rand und derselben Schrift; ein Versatz ist bauartbedingt ausgeschlossen.

Gemessen in Japanisch, Deutsch und Chinesisch: jede Kopfzeile auf derselben Bildpunktstelle
wie ihre Werte.

## 3.145.30 — 2026-12-01

### Die Spalten stimmen jetzt — in jeder Sprache, und sie nutzen die ganze Breite

Julius: **»zwischen name und dauer wäre doch platz zum verschieben«** und **»wenn dauer,
stoppart etc. sich nach rechts verteilen würden, wäre auch genug raum für lange titel«**.

**Die Ursache, die alle früheren Versuche scheitern ließ:** Kopfzeile und Liste hatten
**verschiedene Schriften** (12 gegen 13). Jede Ausrichtung, die ich berechnet habe, galt für
eine Schrift — gezeichnet wurde mit einer anderen.

Jetzt:

1. **Kopfzeile und Liste haben dieselbe Schrift** (13).
2. Aufgefüllt wird in **Punkten**, nicht in Zeichen — Kanji sind breiter als zwei
   Zeichenzellen, deshalb wanderte die Kopfzeile in Japanisch.
3. Der **Überschuß der Fensterbreite wird verteilt** (60 % an die Namensspalte): Die
   Tabelle füllt das Fenster, lange Titel haben Platz.

Gemessen in Japanisch und Deutsch: jede Kopfzeile steht auf derselben Bildpunktstelle wie
ihre Werte (Abweichung 0), die Tabelle reicht bis zum rechten Rand.

## 3.145.29 — 2026-12-01

### Mein Fehler aus 3.145.28 zurückgenommen

In 3.145.28 hatte ich `darstellung_umschalten` als »unbenutzt« gelöscht — der
Schnittstellen-Prüfer zählte nur Aufrufe **innerhalb** von `jamman.py`. Die Funktion wird
aber von `werkzeuge/pruefe_umschaltung.py` aufgerufen; die Prüfung fiel mit
`AttributeError` aus.

- `darstellung_umschalten` ist wieder da.
- `werkzeuge/usb_pruefen.py` zählt jetzt auch die Namen aus `pruefe_umschaltung.py` und
  `pruefe_jamman.py` mit — eine Funktion, die eine Prüfung aufruft, ist nicht tot.

**Geprüft:** `pruefen.sh` läuft wieder durch (42 Prüfungen in Abschnitt 11c).

## 3.145.28 — 2026-12-01

### Aufgeräumt

Zwei ungenutzte Funktionen entfernt (`darstellung_umschalten`, `_felder_unbenutzt`) — der
Schnittstellen-Prüfer hatte sie gemeldet. Keine sichtbare Änderung.

## 3.145.27 — 2026-12-01

### USB-Fehler behoben, Spalten auf den Stand vor dem Test zurück

**1. USB-Modul:** Das Bündel enthielt die Programmdateien in `Contents/Resources/jamman` —
genau der Name, den das Werkzeug als **Programmordner** deutet. Es wollte dort „reparieren"
(`…/Resources/jamman/jamman/greenglass.py`) und bekam *Permission denied*. Der Ordner heißt
jetzt **`programm`**; damit greift die Umräumung nicht mehr, und `greenglass.py` liegt neben
`jamman.py`, wo das Werkzeug es sucht.

**2. Spalten:** Zurück auf den Stand vor dem großen Test (eigenes Label, Schrift 12,
gemeinsame Zeichenrechnung). Meine Versuche mit Punkten, gemessenen Schriften und gezeichneten
Wörtern haben den Versatz in Japanisch **nicht** beseitigt.

**Offen und benannt:** In Japanisch stehen die Kopfwörter nicht genau über den Werten, sobald
die Titel lang sind (`Bamboo-Sampler-Drum-plus`). Gemessen sind es je nach Spalte 15 bis
100 Punkte. Die verläßliche Lösung ist eine echte Tabelle mit festen Spalten (jede Zelle ein
eigenes Feld), nicht ein Textfeld mit Leerzeichen. Das wird als eigener Schritt gebaut und
**vor** dem Veröffentlichen in allen acht Sprachen gemessen.

## 3.145.26 — 2026-12-01

### Feste Spalten in Punkten — kein Versatz durch lange Titel mehr

Julius: **»wie verhindere ich den versatz in japanisch der durch meine titelnamen verursacht
wird«**.

Die Antwort ist strukturell: Bisher hing die Spaltenbreite an der **Zeichenzahl**; die
Namensspalte wurde so breit wie der längste Titel, und die Kopfzeile mußte diesen
Positionen nachrechnen. Jetzt gilt:

- Jede Spalte hat eine **feste Breite in Punkten** (Name gedeckelt auf 420).
- Ein längerer Titel wird mit **»…« gekürzt** statt die Spalte zu sprengen.
- Kopfzeile und Werte benutzen **dieselben Zielstellen** (`SPALTEN_ZIELE`) — die Kopfzeile
  wird dort gezeichnet, es gibt keine Leerzeichen-Suche mehr.

Damit kann **kein Titel** und **keine Sprache** die Spalten verschieben.

Dazu die Meldung »Achtung: … wird vom Pedal nicht gelesen« aus 3.145.25: sie lag über der
Liste und verdeckte die Spalten — sie steht jetzt **darüber**.

## 3.145.25 — 2026-12-01

### Der Hinweis zu übersehenen Ordnern lag über der Liste

Julius: **»nach import von intern ins hauptfenster, fehlen infos im hauptfenster«**.

Die Meldung »Achtung: Patch200 wird vom Pedal nicht gelesen …« wurde in **denselben Rahmen
gepackt wie die Liste**. Dadurch nahm sie der Liste den Platz weg und stand als helle Fläche
rechts über den Spalten — Dauer, Stoppart, Wiedergabe und Tempo waren nicht mehr zu sehen.

Jetzt steht der Hinweis **über** der Liste (`before=rahmen`), als schmale Zeile in der Breite
seines Textes. Geprüft mit einer Karte, die einen Ordner `Patch200` enthält: die Meldung
steht darüber, und alle sieben Spalten sind sichtbar.

## 3.145.24 — 2026-12-01

### Zwei Meldungen von Julius, beide behoben

**1. „das problem mit japanisch ist die länge der titel"**
Ein längerer Titel (»内部メモリ — ペダルからのコピー« beim Import aus dem Pedal) verschiebt
den Aufbau. Die Kopfzeile wurde **einmal** gezeichnet und blieb danach an der alten Stelle.
Jetzt wird sie bei **jeder Größenänderung** neu gezeichnet (`<Configure>`).

**2. „beim umschalten der sprache vergisst das hauptfenster den import vom internen
speicher und nimmt wieder 2TB info"**
Der Sprachwechsel baute das Fenster mit der **beim Start** gemerkten Basis neu — nach einem
Import aus dem Pedal ist das eine andere (die Kopie im Ordner »JamMan-Sicherung/intern«).
Jetzt nimmt er, was das Fenster gerade zeigt (`zustand["basis"]`).

## 3.145.23 — 2026-12-01

### Fenster wieder 1021 × 857 in jeder Sprache — Kopfzeile gezeichnet

Julius hat den Stand **vor dem großen Test** als den besseren bezeichnet. Der ist wieder
hergestellt — und mit der Kopfzeile verbunden, die jetzt auch mit seinen Namen stimmt:

- **Fenster:** 1021 × 857 in **allen acht** Sprachen (gemessen). Vorher sprang es beim
  Umschalten: deutsch 857 hoch, englisch/chinesisch/japanisch 843, französisch 21 Punkte
  breiter.
- **Hinweiszeile:** in jeder Sprache vorhanden (leer, wo es keinen Hinweis gibt), feste
  Höhe 28 Punkte — damit der Aufbau gleich bleibt.
- **Kopfzeile:** wird an die gemessene Spaltenstelle **gezeichnet** (aus 3.145.21) — damit
  steht sie in Japanisch mit seinen Patch-Namen über den Werten.

Geprüft: acht Sprachen je 1021 × 857; Japanisch `名前` über `NUX-trance-bass-26`,
`停止方法` über `終端`, `再生` über `ループ`, `テンポ` über `120 BPM`.

## 3.145.22 — 2026-12-01

### Das DMG-Bündel ist selbsttragend — Ziehen nach »Programme« genügt

Julius zog das Symbol aus dem DMG in den Ordner »Programme« und bekam:

> **Die Programmdateien liegen nicht mehr neben dem Bündel. Bitte das Bündel in den
> entpackten Ordner zurücklegen.**

Zu Recht: Das Bündel war nur eine Hülle und suchte seine Programmdateien **neben** sich.
Im DMG lagen sie dort — nach dem Ziehen nicht mehr.

Behoben:
- Die Programmdateien liegen jetzt **im Bündel** (`Contents/Resources/jamman`). Das Bündel
  trägt alles bei sich; das Ziehen des Symbols allein genügt.
- Die Startdatei sucht **zuerst im Bündel**, dann neben sich — der alte Weg funktioniert
  weiter.
- Im DMG liegen nur noch **drei** Dinge: das Programm, der Ordner »Programme« und die
  Anleitung. Vorher lagen die Programmdateien zusätzlich lose daneben und verwirrten.

Geprüft: Bündel in einen **leeren** Ordner gelegt und gestartet — es läuft und meldet
seine Fassung.

## 3.145.21 — 2026-12-01

### Kopfzeile: nach dem Füllen gezeichnet, mit dem echten Ursprung

Julius: **»japanische bilder habe ich bei deinen schnelltests nie gesehen, nur chinesisch
und die waren korrekt, es ist immer noch falsch … teste nur japanisch«**.

Zwei Fehler, beide erst mit **seinen** Patch-Namen sichtbar (die Spaltenbreiten richten sich
nach dem längsten Wert, „Bamboo-Sampler-Drum-plus"):

1. Die Kopfzeile wurde gezeichnet, als die **Liste noch leer** war — `liste.get(0)` war `''`,
   `liste.bbox(0)` war `None`. Damit fehlte die Bezugsstelle, und die Wörter landeten
   daneben.
2. Der **Ursprung der Liste** gegenüber der Leinwand fehlte: Die Liste sitzt 14 Punkte
   weiter rechts (Einzug des Rahmens). Gemessen sind das `liste.winfo_rootx()` minus
   `leinwand.winfo_rootx()`.

Jetzt wird die Kopfzeile **250 ms nach dem Füllen** gezeichnet, und die Stelle kommt aus
`liste.bbox(0)[0]` **plus** dem Abstand der beiden Widgets. Geprüft mit einer Karte aus
seinen Namen: `名前` über `NUX-trance-bass-26`, `長さ` über `0:34.0`, `停止方法` über `終端`,
`再生` über `ループ`, `テンポ` über `120 BPM`.

**Prüfkarten:** `werkzeuge/demo_karte.py --echt` erzeugt eine Karte mit seinen Namen (nur
für Prüfungen). Veröffentlichte Bilder nutzen weiter Beispielnamen — echte Patch-Namen
dürfen nicht auf die Seite (AGENTS.md, 23.11.2026).

## 3.145.20 — 2026-12-01

### Die Kopfzeile wird gezeichnet, nicht gepolstert

Julius: **»mach die spalten und den versatz gerade«**. Nach vier Fehlversuchen mit
Leerzeichen-Auffüllung ist die Ursache jetzt beseitigt, statt sie zu umrechnen:

**Kopfzeile und Liste haben verschiedene Schriften** (12 gegen 13). Jedes Auffüllen mit
Leerzeichen — egal in welcher Schrift gemessen — landet deshalb irgendwo daneben.

Jetzt steht die Kopfzeile auf einer **Leinwand**, und jedes Wort wird an seine **gemessene
Spaltenstelle gezeichnet**:

- Zielstelle = Einzug des Listentextes (`liste.bbox(0)[0]`) + Position des Wertes in der
  fertigen Datenzeile, gemessen mit der **Listenschrift**.
- Gezeichnet wird das Wort dort mit seiner **eigenen** Schrift.

Es gibt keine Rechnung mehr, die danebenliegen kann: das Wort steht genau da, wo der Wert
steht. Geprüft mit einem Bildausschnitt 1:1 in Japanisch — `停止方法` über `終端`,
`再生` über `ループ`, `長さ` über `0:34.0`.

Das Fenster ist wieder in natürlicher Größe je Sprache (deutsch 1000 × 827, japanisch
1000 × 834).

## 3.145.19 — 2026-12-01

### Die Kopfzeile steht über den Werten — und das Fenster ist wieder wie vor dem Test

Julius: **»die Werte stehen anders als vorher (verschoben)«** und **»japanisch kann so
nicht bleiben«**.

**Zurückgenommen** (Fenster wie vor dem Test):
- Natürliche Fenstergröße je Sprache statt fest 1021 × 857 (deutsch 1000 × 827,
  japanisch/chinesisch 1000 × 839, französisch 1045 × 853 — genau die Werte von vorher).
- Der Hinweis zur vorläufigen Übersetzung erscheint wieder nur dort, wo es einen gibt
  (vorher hatte ich ihn in jeder Sprache als leere Zeile eingefügt).

**Behoben** (die eigentliche Ursache des Versatzes): Kopfzeile und Liste werden mit
**verschiedenen Schriften** gezeichnet — Kopfzeile `schrift(12)`, Liste `schrift(13)`.
Meine bisherigen Versuche haben die Kopfzeile mit der **Listenschrift** aufgefüllt; die
Rechnung stimmte dann, die Anzeige nicht.

Jetzt wird jede mit ihrer **eigenen** Schrift gemessen: die Zielstellen kommen aus der
fertigen Datenzeile (Listenschrift), die Kopfzeile wird in ihrer Schrift bis dorthin
aufgefüllt. Gemessene Abweichung:

| Sprache | vorher | jetzt |
|---|---|---|
| japanisch | −37 Punkte | **−5 bis +4** |
| chinesisch | −31 Punkte | **−5 bis +4** |
| deutsch, französisch | 0 | **−4 bis +4** |

## 3.145.18 — 2026-12-01

### Zurückgenommen: die Spaltenausrichtung

Julius: **„der stand vor dem test mit korrigiertem chinesisch war besser als all das, was
jetzt passiert"** — richtig. Ich hatte in 3.145.16 und 3.145.17 versucht, die Kopfzeile über
den Werten auszurichten, und es wurde zweimal schlechter:

- 3.145.16 richtete nur die Kopfzeile in Punkten aus, die Zeilen blieben bei Zeichen.
- 3.145.17 gab der Kopfzeile Schrift und Einzug der Liste — sie sah dadurch anders aus als
  vorher (größer), ohne daß die Spalten wirklich besser standen.

**Beides ist vollständig zurückgenommen.** Die Ausrichtung funktioniert wieder wie vor dem
Umbau: Kopfzeile und Datenzeilen werden von derselben Zeichenrechnung gebaut. Die
Prüfung, die ich dafür eingebaut hatte, ist ebenfalls entfernt — sie schrieb meine falsche
Annahme fest.

Sichtbar bleibt nur, was wirklich besser ist: das Fenster hat in **jeder** Sprache dieselbe
Größe (1021 × 857 statt 857/843 hoch und 1021 breit in Französisch).

## 3.145.17 — 2026-12-01

### Behoben: Die Kopfzeile hatte eine andere Schrift und einen anderen Einzug

Julius zu 3.145.16: **»das stimmt nicht!«** — berechtigt, und der Grund war ein Denkfehler
von mir: Die **Liste** wird mit `schrift(13)` gezeichnet, die **Kopfzeile** stand auf
`schrift(12)`, und meine Messung rechnete mit `schrift(10)`. Drei verschiedene Größen —
die Ausrichtung konnte so nicht stimmen.

Jetzt gilt: Die Kopfzeile übernimmt **Schrift und linken Einzug der Liste**; beides wird am
Widget gemessen (`liste.cget("font")`, `liste.bbox(0)[0]`). Damit können Kopfzeile und Werte
nicht mehr auseinanderlaufen, auch wenn die Schriftgrößen später geändert werden.

Gemessene Abweichung der Zeichenketten: höchstens 6 Punkte (Auflösungsgrenze durch ganze
Leerzeichen).

## 3.145.16 — 2026-12-01

### Behoben: Kopfzeile stand in Japanisch und Chinesisch neben den Werten

Julius: **»das japanisch war vor dem test nicht versetzt«**. Nachgemessen an der Fassung
**3.145.12** (also VOR allen Änderungen dieses Tages): Die Abweichung zwischen Kopfzeile und
Datenzeile beträgt in Japanisch **-15 bis -37 Punkte**, in Deutsch 0. Der Versatz ist also
alt — er ist nur bisher nicht aufgefallen.

Ursache: Die Spalten wurden nach **Zeichen** aufgefüllt. Die Ersatzschrift zeichnet Kanji
breiter als zwei Zeichenzellen, und die Kopfzeile hat in JEDER Spalte Kanji, die Datenzeile
nur in einigen — dadurch wandert die Kopfzeile.

Behoben: Kopfzeile und Datenzeilen werden jetzt **gemeinsam in Bildpunkten** ausgerichtet.
Gemessene Abweichung danach: deutsch/englisch/französisch/italienisch/spanisch/portugiesisch
**0 Punkte**, japanisch und chinesisch **3 Punkte** (ein halbes Leerzeichen — genauer geht es
nicht, weil nur ganze Leerzeichen aufgefüllt werden können).

Dazu neu: `jamman_fenster_pruefen.py` mißt diese Abweichung in allen acht Sprachen und
schlägt über 6 Punkten an.

## 3.145.15 — 2026-12-01

### Neu

- **Gegenprobe für die Fenstergröße.** Mit `JAMMAN_FENSTER_FEST=0` rechnet das Fenster wie
  vor der Vereinheitlichung; dann muß `werkzeuge/jamman_fenster_pruefen.py` anschlagen.
  Gemessen: alte Rechnung → deutsch 833, englisch/japanisch/chinesisch 819 hoch, französisch
  1021 breit; mit dem Fix alle 1021 × 857. Damit ist belegt, daß die Prüfung den Versatz
  wirklich sieht — und daß Wegklicken von Fenstern das Ergebnis nicht beeinflußt.
- **Die Fensteraufnahmen sind freiwillig.** Ein Prüflauf darf dem Nutzer keine Fenster auf
  den Bildschirm legen: `werkzeuge/jamman_fenster_pruefen.py` prüft die Reihenfolge immer,
  die acht Aufnahmen nur mit `--mit-fenster`. `pruefen.sh` ruft sie ohne auf.

## 3.145.14 — 2026-12-01

### Behoben

- **Fünf neue Texte waren nur deutsch.** Die Prüfung »Texte des Werkzeugs« (Abschnitt 9)
  fand sie sofort: Fehlermeldung bei schreibgeschützter Karte und der Hinweis beim
  Zurückholen eines gelöschten Patches. Jetzt in allen acht Sprachen (998 Einträge je
  Katalog).
- **Demo-Bilder erneuert** — das Fenster ist seit 3.145.13 in jeder Sprache 1021 × 857
  Punkte groß; die Bilder zeigten noch die alte Breite.

## 3.145.13 — 2026-12-01

### Behoben — von zwei neuen Prüfungen gefunden

Die neuen Prüfungen **handeln** statt Struktur zu zählen (siehe unten) und haben zwei
Fehler gefunden, die niemand gemeldet hatte:

- **`zuruecknehmen --patch 7` brach ab** mit »Fehler: Patch7 gibt es nicht«, während
  `loeschen --patch 7` funktionierte: Die Befehlszeile übergibt Text, die Funktion
  verglich mit einer Zahl. Jetzt nehmen alle Befehle »7«, 7, »Patch07« und »patch7« an.
- **Ein gelöschter Patch ließ sich nicht einzeln zurückholen** — nur mit `--alle`. Jetzt
  legt `--patch` ihn aus der Sicherung neu an.
- **Schreibgeschützte Datei zeigte einen Python-Stack** (»PermissionError: [Errno 13]«).
  Jetzt steht da, was los ist und was hilft.
- **Fensterbreite war in Französisch 21 Punkte größer** (1021 statt 1000) — dieselbe
  Fehlerklasse wie die Höhe. Breite und Höhe stehen jetzt in jeder Sprache fest.

### Neu — zwei Prüfungen, die handeln

- `werkzeuge/jamman_ablauf_pruefen.py` — fährt eine Demo-Karte durch die Befehle
  (ändern, verschieben, tauschen, namensform, löschen, sichern, zurückholen, säubern) und
  mißt danach Dateien und Prüfsummen. Dazu ein Rundlauf (sichern → ändern → zurückholen →
  vergleichen) und Grenzfälle (zu lange Datei, schreibgeschützte Datei, fremde Dateien).
  **23 Prüfungen.**
- `werkzeuge/jamman_fenster_pruefen.py` — öffnet das Fenster in allen acht Sprachen,
  vergleicht die Größe und prüft die Reihenfolge der Sprachwahl. **11 Prüfungen.**

Beide laufen als Abschnitt 17b in `pruefen.sh` mit.

## 3.145.12 — 2026-12-01

### Geändert

- **Reihenfolge der Sprachwahl nach Vorgabe:** Deutsch, English, Français, Italiano,
  Español, Português, 日本語, 中文 (Julius: »jamman-de,en,fr,it,esp,pt,jp,cn«). Vorher
  stand 中文 zwischen Español und Italiano, danach war sie alphabetisch sortiert — beides
  nicht seine Reihenfolge.

## 3.145.11 — 2026-12-01

### Geändert

- **Sprachwahl in fester Reihenfolge.** Die Liste stand in der Reihenfolge, in der die
  Sprachen dazukamen — »中文« erschien zwischen Español und Italiano. Jetzt nach
  Sprachkürzel: Deutsch, English, Español, Français, Italiano, 日本語, Português, 中文.
- **Gleiche Fensterhöhe in jeder Sprache.** Julius sah einen »Versatz nur im chinesischen
  Fenster«. Gemessen: deutsch 857 Punkte, englisch/chinesisch/japanisch 843 — je nach
  Schriftart sind die Zeilen unterschiedlich hoch, und beim Umschalten rutschte die
  Tabelle. Das Fenster hat jetzt eine feste Höhe von 857 Punkten.
- **Kopfzeile der Liste steht in Pixeln über den Werten.** Sie wurde nach Zeichen
  aufgefüllt; chinesische Zeichen sind in der Ersatzschrift aber nicht genau zwei Zeichen
  breit, und die Kopfzeile hat in jeder Spalte chinesische Zeichen, die Daten nur in
  einigen. Jetzt wird mit der echten Schrift gemessen und in Pixeln ausgerichtet —
  geprüft in Chinesisch und Deutsch.
- **Der Hinweis zur vorläufigen Übersetzung** ist in jeder Sprache vorhanden (notfalls
  leer) und hat eine feste Höhe, damit nichts verrutscht.

## 3.145.10 — 2026-12-01

### Behoben

- **Absturz beim Start in manchen Sprachen.** `argparse` prüft jeden Hilfetext mit
  %-Formatierung (seit Python 3.13 streng). Die japanische Übersetzung von `--schwelle`
  enthielt ein einzelnes Prozentzeichen — das Werkzeug brach mit
  »ValueError: badly formed help string« ab, bevor es irgendetwas tat. Betroffen war jede
  Sprache, deren Hilfetext ein `%` enthält. Jetzt werden `help` und `metavar` beim Anlegen
  entschärft; geprüft mit Python 3.15 (der Fassung des Melders): `--help` in Japanisch
  und Deutsch läuft durch, Rückgabe 0.

## 3.145.9 — 2026-12-01

### Geändert

- **Installationsanleitung Schritt für Schritt.** Julius: „das install prozedere ist nicht
  sauber beschrieben". Neu stehen beide Wege getrennt in der DMG: das `.pkg` (Doppelklick →
  „Fertig" → Systemeinstellungen → Datenschutz & Sicherheit → „Dennoch öffnen" → zweiter
  Dialog vom Installationsprogramm → Paßwort) und das `.dmg` (ziehen, dann dieselbe
  Freigabe). Dazu „Warum das so ist" und „Wenn etwas nicht klappt".

## 3.145.8 — 2026-12-01

### Geändert

- **Anleitung für macOS 26 und 27.** In der DMG stand, beim ersten Start helfe
  Rechtsklick → »Öffnen« → noch einmal »Öffnen«. Diesen zweiten Knopf gibt es seit
  macOS 15 nicht mehr. Neu: Doppelklick → Systemeinstellungen → Datenschutz & Sicherheit →
  »Dennoch öffnen« → mit Touch ID oder Paßwort bestätigen.
- **Bau:** Das ZIP für die Selbstaktualisierung wird jetzt im Bau erzeugt und angehängt;
  ein zweiter Anlauf wiederholt gescheiterte Aufträge von selbst.

## 3.145.7 — 2026-12-01

### Geändert

- **Das Werkzeug aktualisiert sich jetzt von selbst.** Bisher war die Vorgabe »nur
  melden«: ein Knopf in der Kopfleiste zeigte die neue Fassung, ersetzt wurde erst auf
  Klick. Jetzt wird eine neue Fassung beim Start im Hintergrund geholt und eingesetzt —
  abschaltbar über `update_install=nein` in `~/.jamman-werkzeug.cnf`. Vorher legt das
  Werkzeug eine Sicherung `sicherung-vor-update` an.
- **Selbsttest hängt nicht mehr.** Drei Fehler, die den Prüflauf im Bau stundenlang
  blockierten: die Zeitüberschreitung je Sprache wurde nicht abgefangen, das Kind schrieb
  in eine Pipe, die volllief (und blockierte dann beim Schreiben), und der Auftrag hatte
  keine eigene Frist. Jetzt: 90 Sekunden je Sprache, Ausgabe in Dateien, Notbremse nach
  12 Minuten.

## 3.145.6 — 2026-11-29

### Geändert

- **Keine Versionsnummern mehr in Ordnernamen.** Zwei Stellen betroffen:
  - Das Paket heißt jetzt **`jamman-card-tool.zip`** (vorher `jamman-bruecke-<Fassung>.zip`).
    Beim Entpacken entstand dadurch ein Ordner `jamman-bruecke-3.145.5` — nach jedem Update
    ein weiterer.
  - Die Sicherung vor einer Aktualisierung liegt in **`sicherung-vor-update`** (vorher
    `sicherung-vor-<alte Fassung>`).

## 3.145.5 — 2026-11-29

### Geändert

- **Konstante Bedingung im Selbsttest aufgelöst** (`if True:` mit 79 Zeilen Block) — der Block ist
  jetzt gerade eingerückt, ohne Scheinbedingung.
- **Unbenutzte Zuweisung** in `greenglass.py` entfernt.

## 3.145.4 — 2026-11-29

### Geändert (CodeQL-Qualitätsbefunde)

- **Toter Code entfernt:** eine nie aufgerufene Hilfsfunktion im Selbsttest, eine Umschaltfunktion
  für eine Häkchenzeile, die es seit 19.11.2026 nicht mehr gibt, und eine doppelte Zuweisung.
- **Unerreichbare Anweisung** am Ende der WAV-Kopf-Suche entfernt; **doppelter Import** von
  `collections` auf einen Weg gebracht (modulweit `Counter`).
- **Rückgabewert** einer Funktion, die immer `None` liefert, nicht mehr weitergegeben.

## 3.145.3 — 2026-11-29

### Behoben

- **Windows-Selbsttest meldete an der Taste für „Datei aufspielen" einen Typfehler**
  (`lambda() missing 1 required positional argument: 'e'`). Die Tastaturbindungen der runden
  Knöpfe (Eingabe, Leertaste, Fokus) nehmen jetzt ein fehlendes Ereignis hin. Ursache nicht
  restlos geklärt — der Fehler trat nur unter Windows auf; die Bindung ist nun unabhängig davon
  aufrufsicher.

## 3.145.2 — 2026-11-29

### Geändert

- **Auch beim Schreiben werden Dateien jetzt geschlossen.** CodeQL hatte dieselbe Schwäche auch
  für `open(...).write(...)` gemeldet (vier Stellen in `phrase.xml` und `patch.xml`). Neu:
  `schreibe_text()` mit `with`-Block. Unter Windows war das die Ursache dafür, daß eine eben
  geschriebene Datei noch gesperrt blieb.

## 3.145.1 — 2026-11-29

### Geändert

- **Dateien werden jetzt ausdrücklich geschlossen.** CodeQL meldete 17 Stellen mit
  `open(...).read()` („file-not-closed"). Sie waren in CPython harmlos, unter Windows kann ein
  offener Griff aber das Löschen blockieren. Neu: eine Funktion `lies_text()`, alle zwölf
  Aufrufe darauf umgestellt.

## 3.145.0 — 2026-11-29

### Geändert (Sicherheit und Prüfbarkeit)

- **Sicherheitsprüfung sauber.** Bandit meldete zwei ernste Stellen, beide behoben:
  `hashlib.sha1` ist jetzt als nicht-sicherheitsrelevant gekennzeichnet (dient nur einem
  temporären Dateinamen), und eine Datei wird nicht mehr weltweit schreibbar (`0o666` → `0o644`).
  Dateien bekommen `0o644` statt `0o755`; Starter bleiben ausführbar. Ergebnis: 0 HIGH, 0 MEDIUM.
- **XML von der Karte wird gehärtet gelesen:** höchstens 2 MB, keine DTD, keine Entities. Eine
  präparierte `patch.xml` kann damit nichts aufblähen. (Bandit: „untrusted XML".)
- **Typen geprüft:** mypy meldet nichts mehr (vorher 25 Meldungen in beiden Werkzeugen);
  fehlende Annotationen ergänzt, Windows-Aufrufe gekennzeichnet.
- **`bandit.yaml`** liegt bei: die bewußten stillen Fänge (`try/except/pass`) sind begründet
  ausgenommen, damit der Bericht lesbar bleibt.

### Neu

- **Windows wird jetzt automatisch geprüft.** Die Prüfung lief bisher nur unter Ubuntu — also
  nicht auf der Plattform, auf der das Werkzeug benutzt wird. Neu: Selbsttest in acht Sprachen
  auf `windows-latest`.
- **CodeQL** (GitHub) prüft Sicherheit und Code-Qualität, wöchentlich und bei jeder Änderung.

## 3.144.1 — 2026-11-29

### Behoben

- **Eine alte Schreibweise in einem Kommentar** („muß" → „muss") — keine Wirkung im Programm,
  aber die Rechtschreibprüfung zählt Kommentare mit. Gefunden von der Freigabeprüfung, nicht
  von mir.

## 3.144.0 — 2026-11-29

### Neu

- **Das Werkzeug sagt jetzt, wenn das Pedal einen Ordner übersieht.** An einer Testkarte
  gemessen: 26 Ordner auf der Karte, der JamMan zeigte **25** — `Patch200` (drei Ziffern) fehlte.
  Ebenso `Patch1` (eine Ziffer). Das Pedal verlangt offenbar **genau zwei Ziffern**.
  Jetzt erscheint ein Hinweis unter der Kopfzeile (und in der Listenausgabe), mit Ordnername und
  Ziffernzahl. Geändert wird dabei **nichts** — umbenannt wird nie von selbst.

### Geprüft

- Neue Prüfung `pruefe_namen.py`: zwei Ziffern gelten als lesbar; eine und drei Ziffern werden
  gemeldet; fremde Ordner (`JamManSoloXT`, `.Spotlight-V100`) lösen nichts aus. In die Freigabe
  aufgenommen (29 Prüfungen).

## 3.143.1 — 2026-11-29

### Geändert

- **Glossarprüfung arbeitet jetzt je Schlüssel** statt Wörter über alle Texte zu zählen. Damit
  fallen die vier angeblichen Doppelungen weg: „Liste" ist nicht „Setlist" (spanisch „lista"),
  „Position" ist nicht „Slot" (japanisch „位置"). Übrig: **0**.
- **Glossar nachgezogen**: portugiesisch „Platz" heißt jetzt durchgehend „posição" (die
  Übersetzungen waren schon so, das Glossar hinkte nach).

## 3.143.0 — 2026-11-29

### Geändert

- **Einheitliche Anrede: „Sie".** Fünf Meldungen standen in der du-Form („abschicken musst du
  selbst"), der Rest siezte. Jetzt siezt alles — geprüft von einer neuen Regel.
- **Glossar angelegt** (`notizen/glossar.tsv`): feste Begriffe mit ihrer Fassung in sieben
  Sprachen, **aus dem tatsächlichen Sprachgebrauch gemessen**, nicht gesetzt.
- **Begriffe angeglichen, wo zwei Fassungen nebeneinander standen:** spanisch „ranura" → „plaza"
  (Platz), „lista" → „setlist"; italienisch „posizione" → „posto"; portugiesisch „vaga" →
  „posição"; chinesisch „卡片" → „卡", „列表" → „Setlist", „Patch" → „音色" (außer in
  Geräteschreibweisen wie `Patch01`); japanisch „位置" → „スロット".

### Geprüft

- **Neue Prüfung `pruefe_glossar.py`**: findet Begriffe, die in einer Sprache mit **zwei
  verschiedenen Wörtern** übersetzt sind — genau das, was sonst ein Muttersprachler finden
  müßte. Von neun solchen Stellen sind vier übrig (chinesisch „Patch" sechsmal als Hauptwort,
  chinesisch „列表" einmal, japanisch „位置" einmal, spanisch „lista" einmal) — sie stehen im
  Changelog, damit sie nicht verlorengehen.
- 30 Prüfungen im Werkzeug, 56 in der Übersetzungsprüfung, 29 in der Weblate-Regelprüfung.

## 3.142.2 — 2026-11-29

### Geändert

- **Vor Auslassungspunkten steht im Französischen ein geschütztes Leerzeichen** (U+00A0), damit
  die Zeile dort nicht umbricht — 57 Stellen. Gefunden von LanguageTool (Regel
  „POINTS_SUSPENSIONS_SPACE").

### Ehrlich

- Der erste Anlauf traf mit dem Suchmuster auch die deutschen **Schlüssel** im französischen
  Block und beschädigte sie (63 fehlende Schlüssel). Zurückgenommen und wertweise neu gemacht.

## 3.142.1 — 2026-11-29

### Behoben

- **„mußt" statt „musst"** in vier Meldungen („… abschicken mußt du selbst"). Gefunden beim
  vollständigen Lauf von LanguageTool über alle 987 deutschen Texte — die vorige Runde hatte
  „muß" erwischt, die zweite Person aber übersehen.

### Neu

- **`pruefe_sprachstil.py`**: prüft alle Texte mit LanguageTool (Rechtschreibung und Stil).
  Ergebnis für Deutsch: 408 Hinweise, davon nach Filterung auf vollständige Sätze 35 — und
  davon sind die meisten Fehlalarme (Spaltenausrichtung, Platzhalterzeilen). Echte Funde:
  „mußt" (4). Für Englisch: 865 Hinweise, überwiegend auf eingerückten Protokollzeilen — auch
  Fehlalarme. Chinesisch und Japanisch kann LanguageTool nicht prüfen.

## 3.142.0 — 2026-11-29

### Geändert

- **Begriffe zwischen JamMan und Textwerkzeug angeglichen — 14 Stellen in sieben Sprachen.**
  Weblate meldete sie als „inconsistent": derselbe Begriff war in den beiden Werkzeugen
  verschieden übersetzt. Beispiele: „Kunstlicht" hieß englisch einmal „Indoor light", einmal
  „Artificial light"; „Abend" war portugiesisch doppelt mit „Nacht" belegt („Noite"); „Löschen"
  hieß portugiesisch einmal „Apagar", einmal „Excluir".
  Jetzt gilt je Begriff **eine** Fassung, mit Begründung in `werkzeuge/begriffe_angleichen.py`.

### Geprüft

- **Weblate prüft mit**: 1054 Befunde beim Einlesen, nach Abschalten der reinen
  Ausrichtungs- und Umbruchprüfungen (Absicht: Spaltenausrichtung, schmale Fenster) bleiben
  **142** — davon 71 „unverändert" (Fachbegriffe wie fade, loop, Tempo), 41 Wiederverwendungen,
  0 Widersprüche. Stand: 30 Prüfungen im Werkzeug, 28 in der Weblate-Regelprüfung.

## 3.141.1 — 2026-11-29

### Behoben

- **In einer chinesischen Meldung stand `\n` als Text** statt als Zeilenumbruch — der Nutzer
  hätte „…备份。\n  淡出…" gelesen. Gefunden von **Weblate**, nicht von meinen Prüfungen:
  dessen Prüfung „newline-count"/„escaped_newline" schlägt genau darauf an.

### Neu

- **Weblate läuft lokal** (`werkzeuge/weblate/`, Anleitung im README). Projekt `jamman-text`
  mit den Komponenten `jamman` (987 Texte) und `textwerkzeug` (56 Texte), acht Sprachen.
  Nach dem Einlesen: 1054 Prüfbefunde; nach Abschalten der reinen Ausrichtungsprüfungen
  (Einrückung, doppelte Leerzeichen) bleiben 115 — davon 71 unverändert (Fachbegriffe wie
  „fade", „loop", „Tempo"), 40 Wiederverwendungen, 28 Widersprüche zwischen den beiden
  Werkzeugen, 5 Zeilenumbruch-Abweichungen.

## 3.141.0 — 2026-11-29

### Geändert

- **Vier Meldungen sagen jetzt auch, was zu tun ist** — in allen acht Sprachen:
  „Der Name darf nicht leer sein" → „… Bitte einen Namen eintragen";
  „Die Datei ist nicht lesbar" → „… Bitte prüfen, ob sie noch vorhanden und nicht gesperrt ist";
  „Wellenform nicht lesbar" → „… Bitte die Datei erneut öffnen";
  „Datei zu lang" → „… Bitte eine kürzere Aufnahme wählen".
- **Zwei chinesische Meldungen hatten `%d` und `%s` vertauscht** — beim Anzeigen wäre ein
  Fehler geworfen worden. Gefunden von der neuen Weblate-Regelprüfung.

### Neu

- **`pruefe_weblate_regeln.py`**: die dokumentierten Weblate-Prüfungen nachgebaut, weil auf
  diesem Rechner kein Docker läuft (gemessen). 28 Prüfungen: Platzhalter/Format in Reihenfolge,
  unveränderte Übersetzungen, doppelte Leerzeichen, Rand-Leerzeichen, Auslassungspunkte,
  Wortdopplungen, französischer Satzzeichenabstand, deutsche Reste.
- **`meldung_verbessern.py`**: ändert eine Meldung in allen acht Sprachtafeln — mit Prüfung vor
  dem Schreiben (Eindeutigkeit, Syntax). Zwei eigene Versuche mit Suchen/Ersetzen sind vorher
  gescheitert; das Werkzeug verhindert genau diese Fehler.

## 3.140.0 — 2026-11-29

### Geändert

- **Rechtschreibung nach der geltenden Regel.** Ein Praxistest mit
  [LanguageTool](https://languagetool.org) meldete „muß" als alte Schreibung. Korrigiert:
  34 × muß, 2 × Muß, 43 × läßt, 8 × daß (dazu 6 Stellen im Textwerkzeug). Neue Prüfung
  `pruefe_rechtschreibung.py` hält das fest.

### Neu

- **`pruefe_fehlermeldungen.py`**: prüft, ob eine sichtbare Fehlermeldung auch den nächsten
  Schritt nennt, und schreibt alle 82 sichtbaren Meldungen als Liste zum Durchsehen nach
  `notizen/meldungen-pruefen.txt`.

## 3.139.1 — 2026-11-29

### Behoben

- **Auf kleinen Bildschirmen mit hoher Skalierung paßte das Fenster nicht mehr.** Bisher wurde
  unter 0,4 nur noch 0,4 gewählt (900 px Höhe bei 175 % ergab 942 px). Jetzt wird die Skala
  **gerechnet** statt geraten; unter 0,35 geht sie nicht, weil winzige Schrift die schlechtere
  Antwort wäre.

### Grenzen, gemessen und festgehalten

| Bildschirmhöhe | Skalierung | Ergebnis |
|---|---|---|
| 1080 px | 100 – 175 % | paßt |
| 1200 px | 100 – 200 % | paßt |
| 900 px | ab 175 % | Fenster etwas höher als der Bildschirm (bekannt) |
| 768 px | ab 150 % | dito |

Diese Grenzfälle sind physikalisch: 768 px bei 150 % sind 512 logische Punkte. Neue Prüfung
`pruefe_skala.py` hält sie fest — ein NEUER Grenzfall fällt auf.

## 3.139.0 — 2026-11-29

### Geändert

- **Lesbarkeit auf AAA (WCAG 2.2) gehoben — Text erreicht jetzt 7,0 : 1 in allen fünf
  Farbsätzen.** Vorher lagen neun Textpaare bei 4,7 bis 6,9 : 1 (AA). Nachgezogen: der leise
  Text (auf Fläche, Liste und Knopf), der Hinweis (auf Fläche und Hinweisfläche), der Ton und
  die Auswahlschrift; die Auswahlfarbe wurde so gewählt, daß die Schrift darauf 7 : 1 erreicht.
  **Der Preis, offen gesagt:** „leiser" Text ist jetzt weniger leise — bei AAA muß auch
  Nebentext 7 : 1 haben, die Farbabstufung wird dadurch flacher.

### Geprüft

- Neue Prüfung `pruefe_aaa.py`: 135 Kontrastpaare beider Werkzeuge gegen ihre Grenze
  (Text 7,0 · große Schrift 4,5 · Flächen 3,0) — alle erfüllt.
- `farben_pruefen.py` prüft jetzt gegen 7,0 : 1 statt 4,5 : 1 (46 Prüfungen, alle bestanden).

## 3.138.0 — 2026-11-29

### Neu

- **Japanisch.** Das Werkzeug startet damit in acht Sprachen. Die Fassung ist als vorläufig
  gekennzeichnet（暫定訳です）; Korrekturen von Muttersprachlern sind willkommen.
- **Die Sprachprüfung ist strenger und leiser geworden:** Sie erkennt jetzt auch, wenn eine
  japanische oder chinesische Übersetzung noch deutsch ist (dafür zählt, ob CJK-Zeichen
  vorkommen), prüft Platzhalter **in der Reihenfolge** — und meldet Längen nur noch als eine
  Zeile je Sprache statt als Liste. Dabei fiel ein echter Fehler auf: In einer japanischen
  Meldung waren `%d` und `%s` vertauscht (das hätte beim Anzeigen einen Fehler geworfen).
  Das Einbauwerkzeug bricht bei solchen Abweichungen jetzt ab, statt die Stelle zu überspringen.

### Geprüft

- 30 Prüfungen im Werkzeug, 16 in der Sprachprüfung, 27 beim Sprachstart, alle bestanden.
  In allen acht Sprachen passen alle 30 Knöpfe.

## 3.137.0 — 2026-11-29

### Neu

- **Zwei weitere Sprachen: Italienisch und Portugiesisch (Brasilien).** Damit startet das
  Werkzeug in sieben Sprachen — erkannt aus der Systemsprache, ohne Einstellung. Beide sind als
  vorläufig gekennzeichnet (`Traduzione provvisoria`, `Tradução provisória`); Korrekturen von
  Muttersprachlern sind willkommen.
- **Prüfblatt für Übersetzer.** `werkzeuge/uebersetzungsblatt.py` schreibt alle 987 Texte als
  Tabelle (deutsch · acht Sprachen · Spalte für Korrekturen) nach `notizen/` — als Tabelle und
  als lesbare HTML-Seite. Damit läßt sich eine Übersetzung wirklich abnehmen.

### Geprüft

- Neue Prüfungen: `pruefe_uebersetzung.py` (Lücken, Platzhalter, Zahlen, Längen),
  `pruefe_laengen.py` (passen alle Knöpfe in jeder Sprache?), `pruefe_sprache_start.py`
  (startet das Fenster in der Systemsprache? auch bei unbekannter Sprache englisch).
- Alle 30 Prüfungen bestanden; in allen sieben Sprachen passen alle 30 Knöpfe.

## 3.136.63 — 2026-11-29

### Geändert

- **Bei unbekannter Systemsprache startet das Werkzeug englisch** (vorher deutsch). Julius:
  „bei unbekannter systemsprache immer englisch" — wer etwa türkisch eingestellt hat, kommt mit
  Englisch weiter. Deutsch wird weiterhin **erkannt**, nicht vorausgesetzt; das Textwerkzeug
  hält es seit jeher so.

### Geprüft

- Neue Prüfung `pruefe_sprache_start.py`: für de, en, fr, es, zh wird die Sprache gesetzt
  (Umgebung **und** macOS-Systemeinstellung) und der **Fenstertitel des gestarteten Fensters**
  geprüft — dazu der Rückfall bei Türkisch. 20 Prüfungen, alle bestanden.

## 3.136.62 — 2026-11-29

### Behoben

- **Im Tag-Farbsatz blieben die Eingabefelder schwarz** (gemeldet: „win10 suchfelder im tag
  modus aufdringlich schwarz"). Beim Umschalten wurden Rahmen und Flächen neu gezeichnet, das
  **innere Eingabefeld** behielt aber die Farben des alten Satzes. Jetzt wird es mitgefärbt
  (Hintergrund, Schrift, Einfügestrich, gesperrt/gelesen).

### Geprüft

- Die Umschaltprüfung hat einen neuen Abschnitt: nach dem Wechsel auf „Tag" muß **jedes**
  Eingabefeld die Listenfarbe des Satzes tragen. 42 Prüfungen, alle bestanden.
- Freigabeprüfung: 19 Prüfungen bestanden.

## 3.136.61 — 2026-11-29

### Behoben

- **Unter Windows startete das Werkzeug nach einer Aktualisierung nicht von selbst.** Der
  Neustart startete `python.exe` direkt und abgekoppelt — unter Windows blieb er aus. Jetzt
  wird der **Starter** gestartet (`JamMan-Windows.bat`, `JamMan-macOS.command`,
  `JamMan-Linux.sh`), unter Windows über ein kurzes Hilfsskript, das zwei Sekunden wartet.
  Dazu zwei Marken (`neustart-angefordert.txt`, `neustart-erreicht.txt`), an denen sich ohne
  Raten ablesen läßt, ob der Neustart ankam.
- **Beschriftungen wurden in schmalen Dialogen am Rand abgeschnitten** („Klammern kleben am
  Rand"). Paßt der Text nicht in die Fläche, wird er jetzt eingepaßt statt abgeschnitten —
  auf allen Systemen, nicht nur dort, wo ich messen kann.

### Geprüft

- Neue Prüfung `pruefe_neustart.py`: Bauart, Wirkung (ein echter Starter-Lauf) und Fehlerfall.
- Neue **Freigabeprüfung** `pruefe_freigabe.py`: führt Logik, Standard und Bedienbarkeit beider
  Werkzeuge zusammen — 19 Prüfungen, alle bestanden.

## 3.136.60 — 2026-11-29

### Geändert

- **Einheitliche Beschriftung für die Update-Prüfung.** Das Häkchen heißt jetzt „beim Start
  auf Update prüfen" (vorher „nach Updates sehen"), und der Dialog zur Update-Prüfung trägt
  in beiden Werkzeugen denselben Titel „Update-Prüfung". Damit steht in JamMan und im
  Textwerkzeug dieselbe Sprache für dieselbe Sache.

### Geprüft

- 30 Prüfungen in einem Lauf, alle bestanden; alle Texte in fünf Sprachen übersetzt.

## 3.136.59 — 2026-11-29

### Behoben

- **Nach einer Aktualisierung startete das Werkzeug nicht von selbst** (gemeldet: „win10 tool
  startet nach update nicht selbst"). Es setzte die Dateien ein und bat dann, das Fenster zu
  schließen und neu zu starten. Jetzt startet es sich **selbst neu**: neuer Prozeß mit
  denselben Argumenten, unter Windows ohne Konsolenfenster, danach schließt sich das alte
  Fenster. Schlägt der Neustart fehl, kommt wie bisher der Hinweis.

### Geprüft

- Neustart mit einem Probeskript gemessen: neuer Prozeß läuft (Beweisdatei geschrieben),
  Rückgabe „erfolgreich".
- 30 Prüfungen in einem Lauf, alle bestanden.

## 3.136.58 — 2026-11-29

### Geändert

- **Der Ordner im Paket heißt jetzt immer `jamman-card-tool` — ohne Fassungsnummer.**
  Vorher stand die Fassung im Ordnernamen; nach einer Selbstaktualisierung lag innen die neue
  Fassung, der Ordner trug aber weiter die alte Zahl. Das war irreführend. Die Fassung steht
  ohnehin im Fenster (unten rechts) und im Selbsttest.

**Hinweis für ein schon entpacktes Paket:** Der Ordner darf jederzeit umbenannt werden
(Programm geschlossen) — der Name hat keine Funktion. Nichts verweist darauf.

## 3.136.57 — 2026-11-29

### Behoben

- **Unter Windows war das Fenster weiterhin zu hoch für den Bildschirm** („vollbild immer
  noch kaputt"). Bisher wurde die Oberfläche nur bei „knappem Platz" etwas enger gebaut — das
  war geraten. Jetzt wird sie **gerechnet**: die Höhe bei voller Größe ist gemessen
  (803 Punkte bei 100 %), daraus ergibt sich die größte Skala, die mit der
  Bildschirm-Skalierung noch auf den Bildschirm paßt — bei 125 % 92 %, bei 150 % 66 %.
- **Der Selbsttest zeigt jetzt die Anzeige-Angaben**: Bildschirmgröße, erkannte Skalierung und
  den gerechneten Prozentwert der Oberfläche. Damit läßt sich ein Größenproblem in einer
  Zeile klären, statt zu raten.

### Geprüft

- 30 Prüfungen in einem Lauf, alle bestanden. Die Skalen-Rechnung ist für sieben
  Kombinationen aus Skalierung und Bildschirmhöhe durchgerechnet.

## 3.136.56 — 2026-11-29

### Behoben

- **Die Selbstaktualisierung scheiterte mit „There is no item named '.jamman/jamman.py'"**
  (nachgestellt und behoben): beim Schreiben wurde der Name OHNE den oberen Ordner gesucht,
  obwohl er im Paket MIT Ordner steht.
- **Die Tab-Reihenfolge wurde mit einem festen Zeilenraster geschätzt** (`y / 40`). Seit die
  Knöpfe für zweizeilige Beschriftungen höher sind, fiel dieselbe Zeile in zwei Rasterzeilen.
  Jetzt werden Zeilen anhand ihres tatsächlichen Abstands erkannt (12 px Toleranz).

### Geprüft

- **Ende-zu-Ende:** eine Kopie auf 3.136.50 gesetzt, dann `aktualisieren()` gegen die echte
  Veröffentlichung — 24 Dateien ersetzt, Fassung 3.136.56, Sicherung `sicherung-vor-3.136.50`
  angelegt. Vorher scheiterte derselbe Lauf mit dem KeyError.
- 30 Prüfungen in einem Lauf, alle bestanden.

## 3.136.55 — 2026-11-29

### Behoben

- **Die Selbstaktualisierung suchte die Programmdatei unter einem festen Namen** und scheiterte
  bei älteren Ablagen mit „There is no item named 'jamman/jamman.py' in the archive". Jetzt
  werden alle bekannten Ablagen erkannt (flach, `.jamman/`, `programm/`, `jamman/`, Paket in
  einem Ordner) — ein unbekannter, tiefer Pfad wird bewußt **nicht** geraten.
- **Ein Fehler beim Aktualisieren erscheint nicht mehr als „Unerwarteter Fehler" mit
  englischem Text**, sondern als verständlicher Satz mit dem Weg zur neuesten Fassung.

### Geprüft

- Prüfung mit sechs Paketformen; Gegenprobe: ohne Ordner-Erkennung fällt das Ordner-Paket durch.
- 30 Prüfungen in einem Lauf, alle bestanden.

## 3.136.54 — 2026-11-29

### Behoben

- **Zweizeilige Knopfbeschriftungen standen über den Rand.** „Zurücknehmen (letzter Schritt)",
  „Sicherungen verwalten …" und „Pegeländerung zurücknehmen …" werden umgebrochen, bekamen
  aber nur die Höhe **einer** Zeile. Jetzt richtet sich die Höhe nach der Zeilenzahl und die
  Breite nach der längsten Zeile.
- **Unter Windows war die unterste Knopfreihe hinter der Taskleiste abgeschnitten.** Das
  Werkzeug baut bei knappem Platz jetzt enger (kleinere Listenzeilen und Wellenform, engere
  Knopfreihen) — „knapp" heißt: der Platz in Bildschirm-Einheiten geteilt durch die
  Skalierung ist unter 900. Bei 125 % Skalierung greift das sofort.

### Geprüft

- Neue Prüfungen: jede Beschriftung muß in ihren Knopf passen (auch mehrzeilig), und das
  Fenster muß auf den Bildschirm passen. Gegenprobe mit fester Höhe 28: die Prüfung meldet
  genau die drei Knöpfe.
- 30 Prüfungen in einem Lauf, alle bestanden.

## 3.136.53 — 2026-11-29

### Neu

- **Hinweis in der Kopfleiste, wenn eine neue Fassung bereitsteht.** Statt eines Fensters,
  das beim Start aufpoppt, erscheint ein Knopf **„Neu: 3.136.54"** in der Kopfleiste — ein
  Klick holt die Fassung. Nichts wird mehr ohne Zutun ersetzt.
- **Zwei getrennte Einstellungen:** „beim Start nach Updates sehen" (ja/nein) und
  „Neue Fassungen beim Start gleich einsetzen?" (Vorgabe: **nein** = nur melden).

### Geprüft

- 30 Prüfungen in einem Lauf, alle bestanden. Texte in fünf Sprachen ergänzt.

## 3.136.52 — 2026-11-29

### Behoben

- **Die Selbstaktualisierung hätte seit 3.136.50 keine neue Fassung mehr angenommen.** Sie
  suchte die Programmdatei ganz oben im Paket; seit die Dateien in einem Ordner liegen
  (damit Windows einen Ordner anlegt), hätte sie mit „andere Ordneraufteilung" abgebrochen.
  Jetzt versteht sie **beide** Formen — flach und im Ordner.

### Geprüft

- Eigene Prüfung mit künstlichen Paketen: flach, im Ordner, leer, gemischt — alle vier
  richtig bewertet; dazu eine Gegenprobe, die den Ordnername-Fall absichtlich verfehlt.
- 30 Prüfungen in einem Lauf, alle bestanden.

## 3.136.51 — 2026-11-29

### Behoben

- **Unter Windows war das Fenster unscharf, zu groß und unten abgeschnitten** (gemeldet:
  „vollbild ist fehlerhaft"). Ursache: das Werkzeug meldete Windows keine
  Bildschirm-Skalierung (DPI). Windows vergrößerte dann die fertige Fensterfläche (z. B.
  125 %), während das Werkzeug weiter in 96-DPI-Punkten rechnete. Jetzt meldet es sich als
  DPI-bewusst und setzt die Tk-Skalierung passend — die Schrift bleibt scharf und die
  Knopfreihen passen auf den Bildschirm.
- **Das Fenster wird nie größer als der Bildschirm.** Vorher konnte die unterste Knopfreihe
  hinter der Taskleiste verschwinden.
- **Dunkle Titelleiste unter Windows 10/11**, damit kein weißer Balken über dem dunklen
  Fenster sitzt.

### Geprüft

- 29 Prüfungen in einem Lauf, alle bestanden. Die DPI-Änderung ist auf diesem Rechner
  (macOS) wirkungslos und darf es sein — sie greift nur unter Windows.

## 3.136.50 — 2026-11-29

### Behoben

- **Das ZIP entpackte unter Windows nicht in einen Ordner.** Die Dateien lagen ohne oberen
  Ordner im Archiv; der Windows-Explorer legt sie dann **lose** in den Zielordner (der Mac
  legt von sich aus einen Ordner an — deshalb fiel es hier nie auf). Jetzt liegt alles in
  `jamman-card-tool-<Fassung>/`, auf jedem System entsteht genau ein Ordner.
- **Zwei Protokolldateien lagen im Paket** (`Hoerversuch-log.txt` und ähnliche). Sie
  entstehen beim Betrieb und gehören nicht in die Auslieferung.

### Geprüft

- Entpackt und nachgesehen: ein oberer Ordner, 43 Dateien, keine Protokolle.
- `bilder_pruefen`, `release_pruefen`, Plattformprüfung: alle bestanden.

## 3.136.49 — 2026-11-29

### Behoben

- **Die Patch-Liste stand als weißes Blatt in einem dunklen Fenster.** Ihre Farbe war fest
  eingetragen (`#ffffff` / `#000000`) und folgte dem Farbsatz nicht — die letzte übersehene
  Stelle der Umstellung vom 27.11.2026. Jetzt nimmt sie die Farbe des Farbsatzes, im
  Tag-Bild bleibt sie hell, im Abend- und Nachtbild dunkel.
- **Die Hinweise waren im hellen Bild kaum lesbar.** Die gelben Hinweiszeilen (Nur-Lesen-Modus,
  Kopie-Hinweis, ffmpeg-Hinweis, Übersetzungshinweis) hatten feste Farben: auf dem hellen
  Grund maßen sie **1,80 bis 2,43 : 1** — vorgegeben sind 4,5 : 1. Jetzt hat jeder Farbsatz
  eigene Hinweisfarben: hell **6,1 : 1**, abends 8,6 : 1, nachts 9,3 : 1.

### Geändert

- **Neue Bildschirmfotos** für Deutsch, Englisch und Chinesisch — mit der neuen Oberfläche
  (runde Flächen, fünf Farbfassungen, geordnete Kopfleiste).

### Geprüft

- Die Farbprüfung sieht jetzt **auch den Quelltext** an: feste Farben an Widgets werden
  gemeldet (Gegenprobe: ein eingesetztes `#ffffff` wird erkannt). 46 Prüfungen über fünf
  Farbsätze, alle bestanden.

## 3.136.48 — 2026-11-29

### Neu

- **Runde Knöpfe, Felder und Auswahlfelder** in fünf Farbfassungen (Tag, Abend, Nacht,
  Kunstlicht neutral und warm). Die Fassung folgt der Uhrzeit (7–18 Tag, 18–22 Abend, sonst
  Nacht) oder wird von Hand gewählt. Rahmen sind durchgehend geschlossen und je Element
  abgestuft: die Hauptaktion kräftig, Nebenaktionen dezent.
- **Die Schrift auf der Auswahl** (markierte Listenzeile) wählt sich selbst: für jeden
  Farbsatz wird die besser lesbare von zwei Farben genommen (5,0 : 1 bis 6,5 : 1).

### Behoben

- **Das Fenster fror beim Umschalten der Darstellung ein.** Ursache: das Fenster wurde im
  Menü-Rückruf zerstört und sofort neu gebaut (Reentranz). Jetzt werden die Farben im
  laufenden Fenster gesetzt — gemessen 175 bis 230 ms, der zweite Wechsel auf denselben
  Farbsatz 20 ms.
- **Nach einem Sprachenwechsel blieben Bilder des alten Fensters im Speicher**
  („image … does not exist"), die Oberfläche konnte stehenbleiben. Der Bildspeicher wird
  jetzt bei jedem Fensteraufbau geleert.
- **Die Kopfleiste stand in unlogischer Reihenfolge.** „Sprache" hing weit weg von
  „Deutsch", weil Beschriftungen und Felder in umgekehrter Folge aufgebaut wurden. Jetzt
  paarweise, mit Trennlinie vor den Einstellungen; die Funktion („Pedal über USB") steht vorn.
- **„Struktur melden …" hieß mißverständlich und war dauerhaft grau.** Er heißt jetzt
  „Bericht erstellen …" und erscheint nur, wenn ein unbekanntes Pedal erkannt wird.
- **Die Tab-Taste sprang in der Reihenfolge des Aufbaus** statt über den Bildschirm. Sie
  folgt jetzt der Leserichtung: oben nach unten, links nach rechts.
- **Unter Windows hatte die Startdatei Unix-Zeilenenden** (`JamMan-Windows.bat`: 95 Zeilen
  nur mit LF), was `cmd.exe` bei `goto` und mehrzeiligen Blöcken stören kann. Jetzt CRLF.
- **Unter Linux war die Listenschrift „Consolas"** — eine Windows-Schrift. Die Patch-Spalten
  wären verrutscht. Jetzt DejaVu Sans Mono (Windows: Consolas, Mac: Menlo).

### Geprüft

- 28 Prüfungen in einem Lauf (`python3 ../werkzeuge/pruefe_jamman.py`): Geometrie, Lesbarkeit
  (AAA), Farben (WCAG), Umschalten, Knöpfe, Oberfläche, Aktionen, Ton (Pegel, Fade, Teilen,
  MP3/M4A), Plattformen, Texte, Struktur.
- Angesehen unter macOS und **Windows 10** (Oberfläche wie erwartet). **Linux ist noch nicht
  angesehen** — der erste Start dort steht aus.

## 3.136.19 — 2026-11-28

### Behoben

- **Der Selbsttest `funktionstest --alle-sprachen` stürzte in etwa vier von zehn Läufen ab**
  (SIGSEGV 139 bzw. SIGBUS 138), und der Bericht blieb dabei leer. Ursache: fünf Tk-Fenster
  wurden nacheinander in einem Prozeß gebaut und abgebaut. Jetzt läuft jede Sprache in einem
  eigenen Prozeß; ein Absturz trifft nur diese Sprache und wird als Befund gemeldet
  („Absturz, Rückgabe 139") statt den ganzen Lauf zu verschlucken. Gemessen: 0 Abstürze in
  20 Läufen, vorher 4 in 10.

## 3.136.18 — 2026-11-23

### Geändert

- **`pyserial-nachinstallieren.bat` liegt jetzt im Paket.** Ohne `pyserial` meldet das
  Werkzeug unter Windows „kein Pedal gefunden", obwohl Windows das Pedal als COM3 kennt —
  genau das hat am 23.11.2026 aufgehalten. Die Datei installiert das Paket per Doppelklick,
  sagt „Fertig" und wartet auf einen Tastendruck; sie steht in beiden READMEs und auf beiden
  Werkzeugseiten. Am Programm hat sich nichts geändert.

## 3.136.17 — 2026-11-23

### Geändert

- **Lesen und Schreiben über USB sind jetzt auch unter Windows geprüft.** Bisher stand in
  beiden READMEs „unter Windows noch nicht geprüft". Am 23.11.2026 lief der Weg dort durch:
  Windows 10 (22H2, Build 19045) erkennt das Pedal als COM3, das Werkzeug hat es gefunden,
  eine Sekunde Stille ließ sich auf einen freien Platz spielen, erschien mit 0:01 in der
  Liste und ließ sich wieder löschen — jeder Schritt mit Rückmeldung.
  Dabei aufgefallen und in den Text aufgenommen: ohne `pyserial` meldet das Werkzeug
  „kein Pedal gefunden", obwohl Windows den Anschluß kennt.

## 3.136.16 — 2026-11-23

### Geändert

- **Der USB-Weg braucht kein Laufwerk — das steht jetzt da.** Andere Werkzeuge für dieselben
  Pedale schreiben nur die Speicherkarte, weil der Laufwerks-Modus auf neueren Systemen nicht
  mehr zuverlässig arbeitet. Dieses Werkzeug spricht das Pedal über die serielle Schnittstelle
  an (Greenglass, CDC-ACM) und ist davon unabhängig. Der Satz steht in beiden READMEs und auf
  beiden Werkzeugseiten, samt GitHub-Pages-Fassung. Sonst keine Änderung am Programm.

## 3.136.15 — 2026-11-23

### Behoben

- **Das englische README sagte beim Stereo und beim Delay weiter „assumed", während die
  Tabelle „confirmed" führte.** Neue Prüfung `werkzeuge/belegt_pruefen.py`: sie liest
  beide READMEs, vergleicht Tabelle und Fließtext und verlangt, daß Deutsch und Englisch
  denselben Stand nennen. Gefunden hat sie den Widerspruch in der englischen Fassung,
  nachdem die deutsche schon berichtigt war — das ist der Beweis, daß die Prüfung etwas
  sieht.

## 3.136.14 — 2026-11-23

### Geändert

- **Der Aufbau der Delay-Karte ist vollständig belegt.** Plywood1107 hat in Issue #2 die
  Ordnerliste seiner Karte über USB geschickt: `JamManDelay/` mit `Patch01 … Patch13`,
  darunter `PhraseA/` und `patch.xml`, in `PhraseA` wiederum `phrase.wav` und
  `phrase.xml`. Damit ist auch der letzte offene Punkt geschlossen — der Name der
  Audiodatei. Beide READMEs sagen das jetzt so, statt „angenommen".
## 3.136.13 — 2026-11-23

### Geändert

- **Die Fensterbilder zeigen keine echten Patch-Namen mehr.** Die bisherigen Aufnahmen
  waren mit einer echten Speicherkarte entstanden; auf ihnen standen Patch- und
  Projektnamen sowie der Laufwerkspfad des Verfassers. Die neuen Aufnahmen stammen von
  einer Demo-Karte mit „Example 01 … 12".

## 3.136.12 — 2026-11-22

* **The guide now says “ARM”, not only “Apple Silicon”.** “Apple Silicon” is the
  marketing name; anyone looking for “ARM” found nothing — as happened when the
  hint was searched for. The sentence and the table now read “Intel and ARM
  (Apple Silicon)”; the table already listed `arm64` for Linux.
* Documentation only — the program is unchanged from 3.136.11. 3.136.11 was
  withdrawn because its package still carried the older wording.

## 3.136.11 — 2026-11-22

* **The guide now starts where a normal user starts: with the shortcut.** The
  “Starting it” section opens with a table — `JamMan Card Tool.app` on macOS
  (desktop, Dock or `/Applications`), the desktop shortcut on Windows,
  `jamman-card-tool` on Linux — and only then explains the three starter scripts
  and the two creators. Both languages, same structure.
* **The first start on macOS needs one extra step, and that is now written
  down.** The bundle is not signed, so macOS may refuse to open it: right-click
  → Open → Open again. Without that sentence a normal user would give up.
* Three fixes arrived in the same series (desktop starters on all systems, the
  icon shipped as `jamman.icns`, `aktualisieren` no longer crashing) — the guide
  now mentions them where they matter.

## 3.136.10 — 2026-11-22

* **`aktualisieren` crashed when called from the command line.** The progress
  callback passed by `main()` takes one argument, but `sag()` called it with
  two: `TypeError: <lambda>() takes 1 positional argument but 2 were given`.
  It only showed up on a machine still running 3.136.8 — exactly the situation
  the command exists for. `sag()` now tries the two-argument form and falls back
  to the one-argument form.
* Checked end to end on a copy of 3.136.8: “Lade Fassung 3.136.9 …”, “Fassung
  3.136.9 ist installiert (23 Dateien)”, and the copy reports 3.136.9 afterwards.

## 3.136.9 — 2026-11-22

* **The desktop bundle stayed white on an Intel Mac.** `Verknuepfung-macOS.command`
  built the icon itself with `iconutil` and silently gave up when that produced
  nothing — the bundle then had no `jamman.icns` and Finder showed a blank page.
* The package now carries `jamman.icns` (156 kB) next to `jamman.png` and
  `jamman.ico`, and the creator copies it: package root first, then the copy
  inside the shipped `.app`, and only if neither exists does it build one with
  `iconutil`. It also reports the size of the icon it installed, or says clearly
  that the icon is missing.
* Checked on macOS: the created bundle carries a 156,661-byte `jamman.icns` and
  `Info.plist` names it; the script prints “Symbol: jamman.icns, 156661 Bytes”.

## 3.136.8 — 2026-11-22

* **The bridge package shipped flat — and the tool tidied itself up on first
  start.** `_aufteilung_migrieren()` (written for the transition releases
  3.110–3.120) moves `jamman.py` and `greenglass.py` into `.jamman/`, rewrites
  the three starters and restarts. With a flat package that happened on the very
  first run: afterwards `python3 jamman.py` no longer existed, and anyone who
  had written down that command was stuck. On Ubuntu this showed as
  “Ordner aufgeräumt — das Werkzeug startet neu …” followed by a missing file.
* The bridge package is now built in the tidy layout: `.jamman/jamman.py`,
  `.jamman/greenglass.py`, and the starters keep their normal
  `.jamman/jamman.py` calls. Nothing migrates, nothing moves, both release
  assets have the same structure.
* Checked on Ubuntu 26.04 (Python 3.14, Tk 8.6): no migration message, file
  stays in `.jamman/`, launcher reports 3.136.8, desktop entry created with
  icon, mode 755 and `metadata::trusted true`.

## 3.136.7 — 2026-11-22

* **On Ubuntu the desktop entry showed up with a generic icon — and would not
  start.** Two causes: a relative icon path does not work in a `.desktop` file,
  and GNOME only launches an entry that is marked executable and trusted.
* `Verknuepfung-Linux.sh` now puts the icon where the desktop looks for it
  (`~/.local/share/icons/hicolor/<size>/apps/jamman-card-tool.png`, resized with
  ImageMagick where available), refreshes the icon caches, and writes
  `Icon=jamman-card-tool`. The desktop copy keeps mode 755 and gets
  `metadata::trusted true` via `gio` where available.
* The shipped `JamMan Card Tool.desktop` uses the same icon name and carries the
  GNOME hint in a comment; both READMEs now describe “Allow Launching”.
* Checked with an isolated `HOME`: icon at
  `~/.local/share/icons/hicolor/256x256/apps/jamman-card-tool.png`, entry in
  `~/.local/share/applications` and on the desktop, mode 755, `Exec` and `Path`
  absolute. `sh -n` without findings.

## 3.136.6 — 2026-11-22

* **The starter is now simply there on macOS and Linux.** Until 3.136.5 the
  package only carried programs that *create* a shortcut. Now it also contains
  the result:
  * `JamMan Card Tool.app` — a ready bundle. It works out the tool folder from
    its own location (`Contents/MacOS/start` goes two levels up, one more across),
    so it can be moved into `/Applications` or the Dock and still starts the tool
    next to it. If the program files are missing, it says so on the console and
    in an alert, and exits with 1.
  * `JamMan Card Tool.desktop` — a ready Linux entry that finds its own folder
    through `%k` (including a `file://` prefix and spaces in the path).
* Windows keeps `Verknuepfung-Windows.bat`: a `.lnk` stores an absolute path and
  cannot be relative, so one double-click is unavoidable there.
* Checked: the bundle inside the extracted package starts
  `…/JamMan-macOS.command` from the right folder; copied somewhere else it
  reports the missing program files instead of doing nothing; the `%k` shell
  part resolves paths with spaces and with a `file://` prefix. Package builds to
  22 files, 431 kB.

## 3.136.5 — 2026-11-22

* **A shortcut for the desktop, on all three systems.** Two clicks were too
  many, so the package now carries the means to put the tool where it belongs:
  * `Verknuepfung-Windows.bat` creates "JamMan Card Tool" on the desktop, with
    its own icon, started through `wscript` and `starte-jamman.vbs` — no console
    window flashes up.
  * `Verknuepfung-macOS.command` builds "JamMan Card Tool.app" on the desktop:
    real bundle, real icon (generated from `jamman.png` with `iconutil`), can be
    dragged into the Dock or moved to `/Applications`.
  * `Verknuepfung-Linux.sh` writes an entry to the application menu and to the
    desktop, icon included.
* New in the package: `jamman.ico` (seven sizes, 16–256 px), `jamman.png`,
  `starte-jamman.vbs` (Windows, hides the console), `verknuepfung-anlegen.ps1`
  (the Windows part in PowerShell, so the `.bat` stays readable).
* Both READMEs gained the section "Shortcut on your desktop" / "Verknüpfung auf
  dem Schreibtisch"; `readme_pruefen.py` knows the pair.
* Checked: the flat package builds 18 files; the macOS bundle gets a valid
  `Info.plist` (`plutil -lint`: OK) and a 156 kB `.icns`; the start script points
  at the folder it was created from. On Windows 10 the shortcut was created and
  the chain logged (`Quelle=…python.exe Fenster=…pythonw.exe`).

## 3.136.4 — 2026-11-22 (withdrawn, see 3.136.5)

*The releases 3.136.2 to 3.136.7 were withdrawn — each was replaced within minutes and their faults are fixed in 3.136.8 as well; the entries below stay as a record of what went wrong.*

* **The starter now keeps two interpreters apart.** 3.136.3 could find
  `pythonw.exe` and use it for everything — but `pythonw` has no console, so
  `JamMan-Windows.bat --version` printed nothing and looked broken again.
  Console commands (`--version`, `funktionstest`, every command) use
  `python.exe` / `py -3`; the window uses `pythonw.exe` / `pyw -3`.
* The starter log records both: `Quelle=…` (console) and `Fenster=…` (window),
  so the next report shows which pair was chosen.

## 3.136.3 — 2026-11-22

* **Second Windows start failure, found while testing 3.136.2 on a real
  machine.** With Python installed, the starter chose `py -3w` as the
  windowed interpreter — but the `py` launcher has no `-3w`: it reads that as
  a version selector and answers "No suitable Python runtime found". No
  window, again. The starter now prefers `pythonw` from PATH, then `pyw -3`,
  and only then falls back to `py -3` in a console window.
* `pythonw` (and `pyw`) are checked the same way as `python`: the store
  placeholder below `WindowsApps` is skipped and the candidate has to answer
  `-c "import sys"` before it is used.
* Verified on Windows 10 with Python 3.12: the starter logs
  `Quelle=pythonw`, `--version` prints `JamMan Card Tool 3.136.3`, and the
  self-test runs through.

## 3.136.2 — 2026-11-22

* **On Windows 10 the tool did not start at all — fixed.** The starter looked for
  `python` with `where python` and got the *Microsoft Store placeholder*
  (`…\WindowsApps\python.exe`), a stub that opens the Store instead of running
  Python. The starter started that stub: no window, no message, nothing. It now
  checks every candidate (`py -3`, `python` in PATH, a Python next to the starter)
  by actually running `-c "import sys"`, skips anything below `WindowsApps`, and
  if nothing works it says so plainly — including that `python` may point at the
  Store placeholder — and offers to open the download page.
* The chosen interpreter is written to `jamman-start.log` (`Quelle=…`), so the
  next diagnosis starts with a fact instead of a guess.

## 3.136.1 — 2026-11-22

* **`-h` now speaks the language you asked for.** The help texts are translated
  when the parser is built, but the language was set *after* that — so the help
  stayed German even with `JAMMAN_SPRACHE=en` or `LANG=en_US.UTF-8`. Now the
  language is chosen before the parser is built: command line, then the saved
  setting, then the system. Reported by *Plywood1107* (issue #4).
* **Two translations broke `-h` in other languages.** The percent sign in the
  `--schwelle` help reached argparse unescaped, which aborts with "badly formed
  help string". English, French, Spanish and Chinese help now run through; the
  placeholder of the `dateien` argument is translated as well (`FILES`,
  `FICHIERS`, `ARCHIVOS`, `文件`).
* Checked by running `-h` in all five languages with an empty settings file.

## 3.136 — 2026-11-21

* **Splitting has its own window now.** *Datei teilen* opens the waveform of the
  chosen file: a click sets a marker, a right click removes it, and the same marks
  appear as numbers in the field beside it — clicking and typing both work, always
  in sync. The file is cut exactly at those marks, sample-exact, with no pause
  detection involved. On the command line: `--marker 60 --marker 120`. This closes
  the gap every assistant answer pointed at: *can it cut seamlessly between parts
  without pauses?* Yes.
* **One place for the settings, not two.** The split settings used to sit in the
  main row (parts, pause cutting) and in a second row (marks, threshold, pause,
  fade). All of that lives in the split window now; the main window keeps only the
  *Datei teilen* button. Fewer controls, one obvious path.
* **Thresholds are adjustable** — *Schwelle %* (silence level, default 35) and
  *Pause s* (shortest pause, default 0.25), likewise `--schwelle` and `--min-pause`.
  Until today both were fixed in the code.
* **All pauses at once** — the button *Alle Pausen als Marken* fills the marks from
  the pause detection, so the number of parts follows from the recording instead of
  being given. Two pauses between three song parts give three patches — what the
  assistant claimed and what was not true before.
* **The window shows what will happen**: the planned boundaries appear as
  `3 Teile: 0:00.0–0:12.0 · 0:12.0–0:26.0 · 0:26.0–0:40.0` before anything is
  written. With marks set, the parts field and the pause switch are greyed out —
  they would be ignored anyway.
* **Fade at the seam** — *Fade ms* / `--fade-naht 3` puts a short ramp at the start
  and end of each part, so a cut that does not land on a zero crossing no longer
  clicks. Default 0: without it the cut stays sample-exact and nothing is changed.
* **The USB list shows duration, stop mode and loop type.** Until today it said only
  the patch name and a bare "—", because the duration lives in the WAV and pulling
  the audio at 1.3 MB/s would take minutes. Now the tool asks the pedal for the file
  size (`info()`, about 20 ms) and reads the first 4 KB of the WAV to get rate,
  channels and bit depth; the duration follows from both. Measured on the real pedal:
  **35 patches with name, duration, stop mode and loop type in 2.4 seconds.** The
  calculation uses the values from the header, not an assumption about 44.1 kHz, so
  older recordings stay correct — if the header cannot be read, the list keeps "—".
* **The fetch button follows the connection.** In the *Pedal über USB* window,
  *Ins Hauptfenster holen …* is greyed out until a pedal actually answers, and while
  a transfer runs. It used to be clickable without any connection and only replied
  with a hint.
* **Three locks corrected** (audit of every button, 21.11.2026): *Datei teilen* was
  greyed out when no patch was selected, although splitting only needs a card — the
  file is chosen inside the window. *Anhören* was blocked in read-only mode,
  although listening changes nothing. And without any card the buttons that need one
  are now disabled instead of answering "Erst eine Karte wählen": *Neu laden*,
  *Datei aufspielen*, *Datei teilen*, *Alle normieren*, *Lücken schließen*,
  *Karte auswerfen*, *Pegeländerung zurücknehmen*, *Zurücknehmen*, *Anhören*,
  *Stopp*. Everything that works without a card stays usable (*Karte wählen*,
  *Aktualisieren*, *Selbsttest*, *Pedal über USB*, *Sicherungen verwalten*).
* Measured on a synthetic 40 s file (three tones, two pauses): clicks at 12 s and
  26 s give three parts whose boundaries sit exactly there; *Alle Pausen als Marken*
  gives 14.00 and 28.00; a 3 ms fade starts and ends at 0 and keeps the length at
  exactly 3.0000 s. Checked in all five languages by screenshot.

## 3.135.3 — 2026-11-20

* **A table of proof at the top of the card chapter.** Device, device folder, who
  confirmed it, and what is still open — one glance instead of prose spread over
  three sections. The Delay's open point (audio file name) is named inside the
  table, not buried.
* **The screenshot moved to the first screen.** It sat below half the manual.
* **The exit moved to the first screen.** "Export everything …" is now mentioned
  next to the intro: whoever stops or migrates takes the music along.
* **Titles that say something**, and the intro names the Delay (it still said
  "Solo XT and Stereo" while the text below mentioned the Delay).
* Idea from *Retroactive*: compatibility table, screenshot first, and the end of
  life named at the top instead of the bottom.

## 3.135.2 — 2026-11-20

* **Issue forms in the repository.** Two templates: *report a bug* (version,
  system, device, what happened, log excerpt — required fields) and *contribute a
  card structure* (for an unknown pedal). Plus a config that points to the FAQ
  first. What we otherwise ask in every mail is now asked by the form.
* **`Belege/` in the repository.** The evidence behind "confirmed, not assumed":
  the real Delay `patch.xml` and `phrase.xml` from issue #2, and the Stereo
  confirmation — with date, source and what they do *not* prove.
* **`werkzeuge/readme_pruefen.py`.** Compares the structure of
  `README.de.md` and `README.md` through a translation table of section titles.
  It found two sections in the wrong order (Support/Licence) — aligned now.
  Runs as part of `alles_pruefen`.
* READMEs: a sentence that translation fixes are welcome.

## 3.135.1 — 2026-11-20

* **Four sections added to both READMEs** — the questions that otherwise arrive
  as individual mail:
  * **Questions and answers:** reader or USB, which Python, why copy the card
    first, blocked `.command`, going back to an older version, price, languages.
  * **If something is wrong:** press the self test, note the version, send
    `jamman-fehler.log`, name the system.
  * **What stays on your computer:** settings, backups, export folder, log — and
    what deleting them does not touch (the card).
  * **What users say:** two real quotes with dates (a Stereo owner, DigiTech
    support) — no invented praise.
* Idea from *Mac Mouse Fix*: its README answers the recurring questions in one
  place instead of in hundreds of threads.

## 3.135 — 2026-11-20

* **"Export everything …" — the card's contents without the tool.** A new command
  (`jamman.py herausgeben --karte <path> --ziel <folder>`) and a button in the
  backup window copy every track as an ordinary WAV file, named after its slot and
  patch name, plus `karte.csv` (slot, name, file, length, stop mode, playback,
  tempo, rhythm) and a `LIESMICH.txt` explaining it. Those files need no tool: a
  WAV is a WAV, and the list is text. Nothing is written to the card.
* **Why:** a card should not hold anyone hostage. If this tool ever stops working,
  or a pedal dies, the music is still there and still usable. (The idea came from
  looking at *Retroactive*, which tells its users when the end is near and how to
  move on.)
* README de/en: what the tool does **not** need (no admin password, no
  installation, no notarisation), and what to do if macOS blocks the `.command`
  starter (`xattr`, `chmod`).
* The self test now checks the export on its test card: file count, CSV rows,
  LIESMICH.

## 3.134.1 — 2026-11-20

* **The Delay card layout is confirmed, not assumed.** Plywood1107 sent the real
  `patch.xml` and `phrase.xml` from his pedal (issue #2): same fields as the Solo
  XT and the Stereo, only the root element differs — `device="JamManDelay"`.
  Both READMEs now quote that instead of "assumed".
* **Still open, and named as such:** the file name of the audio inside `PhraseA`
  was not shown — only the XML. Copy the card before the first write.
* Our own template for a new patch gains `<Author />`, so the metadata block
  matches what the pedal itself writes.

## 3.134 — 2026-11-20

* **An unknown JamMan is no longer turned away.** A card folder that looks like a
  JamMan but is not one of the known devices (`JamManSoloXT`, `JamManStereo`,
  `JamManDelay`) now opens in **read-only mode**: the tool lists the patches,
  shows the real device name in the title, and disables everything that writes.
  The layout is not verified, so nothing is written — not even by accident.
* **"Report structure …"** writes a small ZIP into `~/JamMan-Strukturbericht/`:
  folder names and the XML files, with text values replaced by `…` (patch names
  and descriptions stay on the owner's machine) and **no audio**. The owner
  decides whether to pass it on. That turns any owner of an unknown pedal into a
  possible source of evidence — the missing piece for the Solo HD.
* Command line: `jamman.py struktur --karte <path>`; writing commands answer with
  the read-only explanation instead of failing silently.

## 3.133.3 — 2026-11-20

* **The list columns are aligned in every language.** The widths were written
  into the code and fitted German words; French "immédiatement" or Spanish
  "fundido" pushed the following columns out of line, and the header used
  different widths than the rows (8 vs 12 characters). Widths are now computed
  per language from the longest actual value, and Chinese characters count
  double (they are twice as wide in a monospace font).
* **The self test checks the column layout** in all five languages: it builds
  header and rows with the longest values each language can produce and reports
  an incomplete structure. It cannot judge taste, but it can see a broken table.

## 3.133.2 — 2026-11-20

* **Sorting actually sorts now.** The menu compared the German labels
  ("Name", "Dauer") against the internal keys ("name", "dauer"), so neither
  branch was ever reached — the list always stayed in folder order. Found while
  fixing the labels for the Chinese window.
* **The sorting menu shows translated labels.** It displayed the raw keys
  ("ordner", "laenge") in every language; in Chinese that read "order". The
  fourth option "Länge" was a second name for the duration and is gone — three
  modes remain: folder, name, duration.
* **List values translated:** "fade", "loop" and "single" stayed German/English
  in all languages; they now read 淡出 / 循环 / 单次 (and fondu / boucle /
  unique, fundido / bucle / único). Seen in the Chinese window.

## 3.133.1 — 2026-11-20

* **Evidence for the Delay folder name.** Plywood1107 queried the pedal over USB
  in issue #2: it reports `InternalPatchFolderPath /mnt/nandfs/JamManDelay/` and
  `RemovablePatchFolderPath /mnt/sdfs/JamManDelay/`. Both READMEs now quote that
  instead of only assuming the name. The patch layout below it is still
  unverified, and the text says so.

## 3.133 — 2026-11-20

* **The JamMan Delay is recognised as a third device.** Suggested by
  **Plywood1107** in pull request #3: `JamManDelay` joins `JamManSoloXT` and
  `JamManStereo` in the list of device folders. The card layout is *assumed* to
  be the same — it is not confirmed, and the README says so. Recognising the
  folder is harmless; writing still requires an explicit command and always
  backs up first.
* **The error message lists the supported folders** instead of naming two, so a
  fourth device needs no change there.
* Ported by hand instead of merging: the pull request was based on 3.119 and
  main was 28 commits ahead, so a merge would have undone the work in between.

## 3.131.4 — 2026-11-19

* **The settings row "Aktualisierung" is gone.** Both switches now sit where
  they are used: "Update beim Start" in the dialog behind "Aktualisieren", and
  "Selbsttest nach Update" in the dialog behind "Selbsttest …". Fewer controls in
  the window, same options — the dialog reads and writes the same settings.
* Window layout: one row less; the self test now counts 33 buttons instead of 35.

## 3.131.3 — 2026-11-19

* **The option now sits where it is looked for: in the self test dialog.** The
  author expected "after each update, check automatically" below the self test
  question, not in the settings row. The dialog now carries a check box with
  exactly that wording; it writes the same setting as the row. Both places stay
  in sync.

## 3.131.2 — 2026-11-19

* **The new check box was invisible.** "Selbsttest nach Update" was added to the
  same row as the other three settings; with four labels that row no longer fits
  and the box was pushed out of the window — created, packed, but never drawn.
  The two update settings now have their own row ("Aktualisierung: Update beim
  Start · Selbsttest nach Update"). Checked with a screenshot, not assumed.
* **The self test now reports controls that never become visible.** It counts
  buttons and check boxes that exist but are not mapped — the class of defect
  that hid the box above.

## 3.131.1 — 2026-11-19

* **An update that 3.131 can actually see.** The self-test-after-update option
  was added after 3.131 had been published. The updater compares version
  numbers, and (3, 131) is not smaller than (3, 131) — so an installed 3.131
  would never have received it. 3.131.1 is the same code with a third number
  that compares newer, so one click on "Update" inside 3.131 brings it in.
* **Self test after an update** (the actual feature): a check box in the settings
  row; after the next successful update the tool runs the self test once in the
  background on the following start and shows the usual report.
* **The window re-measures 200 ms after opening**, because on Linux some check
  boxes are mapped later — French "Mise à jour au démarrage" was clipped.

## 3.131 — 2026-11-19

* **Self test after an update, if you want it.** New check box in the settings
  row. With it, the next successful update leaves a marker; on the following
  start the tool runs the self test once in the background and shows the same
  report as the button in the header. Nothing runs by itself if the box is off.
* **The window re-measures a second time, 200 ms after opening.** On Linux some
  check boxes are mapped after the first layout pass, so the first measurement
  missed them: French "Mise à jour au démarrage" was clipped. Now the window
  measures right away and again shortly after; the self test waits for that
  before it judges.
* Reported by the check from 3.128/3.130 on GitHub's Linux runner — a defect that
  does not appear on macOS.

## 3.130 — 2026-11-19

* **Only real clipping is reported now.** 3.128/3.129 also complained when the
  window was narrower than everything it contained — but a long status line
  somewhere makes the window request wider without anything being cut. The test
  now reports clipped buttons and checkboxes only. Reason: the own check failed
  the build on GitHub for French and Spanish although nothing was cut.
* **The window grows once if a button would be clipped.** Rather than only
  reporting it, the window adds the missing pixels (up to the screen edge).

## 3.129 — 2026-11-19

* **The window grows again after the layout settles.** The new width check
  proved its worth on the very first CI run: on GitHub's Linux runner the French
  window was 1048 px wide while its content needed 1148, because the size had
  been measured one layout pass too early. The window now re-measures up to
  three times and only ever grows.
* Found by the check added in 3.128 — the measurement caught a real layout
  shortfall that the author would not have seen on macOS.

## 3.128 — 2026-11-19

* **The self test now measures labels.** For every button, checkbox and label it
  compares the width it got with the width it needs and reports
  "clipped label: …". Found this way: nothing yet — but the class of defect that
  the author spotted with his eyes ("Pegeländerung zurücknehmen …" clipped in
  German and French) is now checked on every machine. Proven with a squeezed
  button in a narrow frame: 120 of 235 pixels → reported.
* **The remembered window size is kept.** It was applied at start and then
  overwritten by the computed size, so "remember size and position" never
  worked. Now the saved size wins; it only grows when the content needs more.
* Anything else unchanged.

## 3.127 — 2026-11-19

**Documentation for reviewers — no change to the program itself.**

* **`ARCHITEKTUR.md`** — the three rules that hold everywhere (never write
  without a backup, never write half a file, never rename folders that belong to
  the device), the layers, why everything is one file, where state lives.
* **`SICHERHEIT.md`** — what is written where, in which order
  (backup → `.part` → check → `os.replace`), what happens when the card is full
  or the cable is pulled, what the firmware transfer does and does not touch,
  and which network calls exist (one update query, no telemetry). Each claim has
  a `grep` command beside it so it can be checked.
* **`ENTWICKLER.md`** — the checks in order, how to build a release, the rules
  when changing something, where the knowledge about card format and USB
  protocol comes from.
* **`.github/workflows/pruefen.yml`** — linter and self test (five languages,
  Tk under xvfb) run on every push. First run: green in 6 s and 26 s.

## 3.126 — 2026-11-19

**Code cleaning, checked with a linter (`ruff`), without changing behaviour.**

* **Two real defects found and fixed.** `Ctrl/Cmd+A` in the USB window was bound
  to a function from another scope — the call failed silently and the shortcut
  did nothing. And "Undo" in the USB window read the storage of the last backup
  but never used it, so it could restore into the wrong storage; it now asks to
  switch first.
* **Duplicated translation entries removed** (54 pairs). Where two entries had
  different wording, the earlier one was dropped so the text stays exactly as
  before.
* **Dead code removed:** an unused conditional with a typo (`FARBE_HINTERGUND`),
  unused local imports, an unused button reference, unused loop and unpacked
  variables. The shared list of progress bars moved to module level.
* **`ruff.toml` added**: the rules that are deliberately not followed carry a
  written reason (blind `except` for GUI robustness, `%`-formatting, nested
  `if`/`with`, German typography).
* **Checked after every step:** German/English/French/Spanish/Chinese window
  test, translation check, USB check — all without findings. The linter now
  reports no errors.

## 3.125 — 2026-11-19

* **German words gone from the other four languages.** The list showed the stop
  mode and rhythm untranslated ("sofort", "ende", "ohne", "klick") and the line
  under the waveform was hard-coded German ("Klick in die Spur springt
  dorthin"). Both now go through the translation table; "sofort" was missing
  entirely. Found while taking new screenshots for the README.
* **The self test now looks for German words in foreign languages.** It reads
  every visible label, button and list row and reports leftovers. Proven
  against the bug it was written for: with the old code the English run reports
  "German text left in the display: sofort". For that the test card now carries
  a stop mode and a rhythm — before, both columns showed "?" and there was
  nothing to read.
* **The self test follows `--sprache`.** It used to test the system language
  whatever was asked for, so an English run still said "window (de)".
* **No more false finding about progress windows.** The start-up backup runs in
  the background; when the window closed, the counter stayed at 1. The test now
  looks at each bar and only reports those whose window still exists.
* **New window pictures** for the README (German, English, Chinese): current
  button rows, a selected patch with waveform.

## 3.124 — 2026-11-19

* **Report by e-mail.** The self test report window offers "Per E-Mail senden":
  it opens the mail program with subject and report filled in. The sender still
  presses send — nothing leaves the machine by itself. Added because the issue
  route needs a GitHub account, and because GitHub does not notify you about
  your own actions.

## 3.123 — 2026-11-19

* **No button is cut off any more, checked in all five languages.** Equal-width
  grid columns squeezed long labels; long labels now wrap onto two lines and the
  button font follows the screen width. "Blättern" moved to its own row.
* **A flat update no longer makes a tidy folder flat again:** program files go
  into `.jamman/`, text files into the help folder.
* **"vormerken" was mistranslated** — French said "préparer", now "réserver".

## 3.122 — 2026-11-19

* **The starters stay executable.** An update rewrote them without their
  execute permission, so `JamMan-Linux.sh` did nothing after a double click. The
  updater now takes the mode from the ZIP entry, and every start repairs it.

## 3.121 — 2026-11-19

* **The folder tidies itself.** A flat installation (3.120) rearranges on the
  next start: program into `.jamman/`, extras into the help folder, starters
  rewritten, then it restarts. Nothing is deleted, only moved.

## 3.120 — 2026-11-19

* **Bridge release for versions up to 3.117.** Those cannot install a package
  whose program sits in `.jamman/`: their updater wants a flat `jamman.py` and
  skips paths beginning with a dot. 3.120 is flat on purpose, so one click in
  3.117 installs it again.

## 3.119 — 2026-11-19

* **The self test report can be sent with one click — but only by you.**
  It stays on your machine (`jamman-fehler.log` and the window). The report
  window offers "Kopieren" and "Als Issue vorbereiten", which opens a GitHub
  issue with the text filled in; you press Submit. Nothing is sent by itself —
  the report contains system details and file paths.
* **A "Selbsttest …" button sits in the top bar** (next to "Aktualisieren").
  It asks first, runs the check in the background and shows the report.

## 3.118 — 2026-11-19

* **Nothing is sent to the author by itself.** The self test report stays on the
  machine (`jamman-fehler.log` plus the window). The report window has
  "Kopieren" and "Als Issue vorbereiten", which only fills in a GitHub issue in
  the browser — the user presses Submit. Checked: the window offers
  Schließen · Kopieren · Als Issue vorbereiten.
* **The help folder is named in every supported language.**
  `Hilfe-Help-Aide-Ayuda-帮助/` — a user recognises their own word without
  guessing. The package is now built with Python's `zipfile`
  (`werkzeuge/baue_jamman_zip.py`) instead of `zip -r`, because Info-ZIP writes
  names without the UTF-8 flag and the Chinese part arrived as garbage on
  Windows. Checked: the entry carries the flag, unpacks with the correct name,
  and the self test runs from the unpacked package.
* **Every user can test the tool themselves.** New command
  `jamman.py funktionstest` (also via the starter: `JamMan-macOS.command
  funktionstest`, `JamMan-Windows.bat funktionstest`, `./JamMan-Linux.sh
  funktionstest`, with `--alle-sprachen` for all five languages). It creates a
  test card in the temp folder, runs list/backup/change/normalise on it, then
  builds the real window, selects a patch, presses every button and closes
  dialogs — no pedal, no internet. Findings name the button
  (`Umbenennen: RuntimeError: …`), go to `jamman-fehler.log` and set exit code 1.
  Counter-checked: a deliberately broken copy in /tmp is reported, the real
  build is silent in all five languages.
* **An abort is an abort, not an error.** After closing during a ZIP backup the
  window said "Fehler beim Sichern:" — it now says "Abgebrochen — keine Datei
  geschrieben." and rebuilds the USB connection, because a interrupted transfer
  often leaves it half-open (that was the second failure). The `.part` file is
  removed by the ZIP writer itself: checked — abort leaves neither the target
  nor the `.part`, a complete run renames the `.part`.
* **The USB window shows progress too.** "Sichere als ZIP …" writes per patch
  and reports `Sichere: Patch07` with the matching share; fetching shows
  `%d von %d Patches gelesen`. The bar is the same window, driven by the
  message queue that was already there.
* **Closing that window while it works now asks.** Before, the window went away
  and the ZIP kept being written unseen; a half file stayed behind. Now it asks
  "Es läuft noch eine Arbeit. Abbrechen und das Fenster schließen?", sets the
  abort flag, waits up to five seconds and removes the unfinished file. The ZIP
  is written as `.part` and renamed only when complete — checked: final file
  present, no `.part` left.
* **No bar for work that takes a blink.** A settings-only change is done in
  milliseconds; the window appeared, flashed and vanished. It is now shown only
  if the work is still running after 0.35 s (measured: 23 ms work → no window,
  947 ms work → one window, closed afterwards).
* **The undo dialog is shorter.** It said "Die Aufnahme bleibt unberührt — sie
  war in dieser Sicherung nicht enthalten." The fact matters (only settings come
  back, the recording is untouched), the explanation did not: now "Die Aufnahme
  bleibt, wie sie ist. Der jetzige Stand wird vorher gesichert."
* **The bar moves the whole time now.** It only jumped right before closing,
  because the settings change reported just two steps. It now reports each
  phase (`Sicherung anlegen …` 0.10, `Einstellungen schreiben …` 0.40,
  `Aufnahme bearbeiten …` 0.55, `fertig` 0.95) and, while a phase runs, creeps
  forward slowly — capped just below the next mark, so it never pretends to be
  finished. Measured: 0.20 → 0.32 in twelve ticks, then 0.95 on the real report.
* **Three progress windows stacked up — found and fixed.** The bar's build
  method never stored its window, so every `setzen` opened a *new* window; three
  messages meant three windows, and only the last one was ever closed. Seen
  19.11.2026 on "Einstellungen anwenden". Now one window is built once and
  closed once (checked: no window left, counter back to 0). Bars can also no
  longer be opened from inside a worker thread.
* **The heavy work no longer freezes the window.** Backing up, rescuing,
  deleting and applying settings run in a worker thread now; only the bar is
  drawn in the main thread, fed through a queue. Measured with a stand-in that
  sleeps 0.75 s: 19 window events were handled while it ran, so macOS shows no
  beachball. The old bar also opened empty for a moment — it now starts with
  `einen Moment …`.
* **A bar for "Einstellungen anwenden" too.** Applying stop mode, playback,
  rhythm, fade or level rewrites the recording; the window now shows
  `Sicherung anlegen …` → `Liste neu lesen …` → `fertig`. Only one bar can be
  open at a time, so the automatic backup bar does not stack on top of it.
* **The program folder is hidden.** It is called `.jamman` now, so the Finder
  and any Linux file manager keep it out of sight; what remains visible is three
  starters, two READMEs, the licence and `hilfen/`. Windows shows the name with
  a leading dot, which reads as "system, hands off". The self-update knows the
  folder and does not treat it as a dotfile to be skipped.
* **The folder is tidy now.** At the top there are three starters (one per
  system), the two READMEs, the licence and two folders: `programm/` with the
  tool itself (`jamman.py`, `greenglass.py`, the screenshots) and `hilfen/` with
  the console starter, the text-menu starter, the old short names as forwarders
  and the text files (CHANGELOG, donations, ffmpeg help). The console `.bat` no
  longer sits next to the obvious starter.
* **The self-update knows both layouts.** It unpacks into the package root when
  the program lives in `programm/`, checks the version inside
  `programm/jamman.py`, and moves leftovers of the flat layout into the hidden
  folder `.alt-aufteilung-<date>` — nothing is deleted.

* **A progress bar for file work.** Backing up a whole card, rescuing the
  irreplaceable patches, normalising and deleting old backups now show a small
  window with a bar and a line like `12 von 340 Dateien · 210 MB`. The work
  still runs in the main thread, so nothing can wedge; the bar is redrawn at
  every step. Patches above 30 MB get a bar even without being asked — that
  covers the backup every change takes before it writes.
* **The starter files name their system.** `JamMan-macOS.command`,
  `JamMan-Windows.bat`, `JamMan-Windows-Konsole.bat`, `JamMan-Linux.sh`,
  `JamMan-Textmenue-macOS.command`. The old short names stay as three-line
  forwarders, so existing shortcuts and forum posts keep working. A single
  launcher for all three systems is impossible: Windows only runs `.bat` on
  double-click, macOS only `.command`, Linux needs the execute bit.
* **The starters pass arguments through.** `./JamMan-macOS.command --version`
  printed the version and then started the text menu — the launcher forced
  `gui` and dropped the argument. With arguments it now runs them as given.
* **Two failures on Python 3.9 (Apple's `/usr/bin/python3`).** The crash report
  itself crashed, because `traceback.format_exception(exc)` needs three
  arguments there — the real error stayed invisible. And when the text menu got
  no input (double click, closed stdin) it ended in a traceback instead of a
  sentence. Both fixed and checked: `JamMan-Linux.sh --version` prints the
  version and stops.
* Copying is done file by file (`shutil.copy2`, so times and permissions stay)
  for the sake of the count; measured: 16 files in 4 steps, card copy of
  8 patches complete, normalising 5 patches reports 0.2 → 1.0.

## 3.117 — 2026-11-19

* **Gaps are visible, and can be closed on demand.** After deleting a slot the
  numbering has a hole: the window now says `Lücke bei Platz 10 — „Lücken
  schließen" rückt die folgenden Plätze nach vorn.` and there is a **button of
  that name**. Nothing is renamed by itself — closing a single gap in a card
  with 34 patches renames 25 folders, and every setlist that refers to slot
  numbers would then point somewhere else.
* **The search understands slot numbers.** Typing `10` now finds slot 10 (the
  folder is called `Patch010`); if that slot does not exist the list says
  `Platz 10 ist nicht belegt — die Liste hat eine Lücke.` instead of `0 von 34`.
* **The confirmation for "Alle normieren" tells the truth.** It still said the
  whole card would be backed up and named a duration; now it says that patches
  which already match stay untouched and only the others are backed up and
  rewritten. No extra question in between — one confirmation, then it runs.
* **Stoppart, Rhythmus and Wiedergabe go back to "wie Vorlage" after an undo.**
  Reported 19.11.2026: patch 1 was set to a reversed loop, then undone — the
  patch was a plain loop again, but the field still showed the "loop ↺" symbol.
  Those three fields describe what you are about to apply, not what the patch
  is; after an undo they start clean. Verified in the running window: after
  "Zurücknehmen" the field reads "wie Vorlage" and `phrase.xml` holds
  `IsReversed>0`.
* **Setlists are a list too.** After closing the gaps, "Setlists anpassen" shows
  the setlist files found in the last used folder — name and number of slots,
  all preselected, single ones clicked off — instead of asking for a folder.
  Each rewritten file is copied to `<name>.gesichert-<time>` first. "Anderer
  Ordner …" switches the folder and is remembered. Verified: a file with three
  slot lines had two rewritten (`Patch11`→`Patch10`, `Patch12`→`Patch11`), the
  third left alone, backup beside it.
* **Shortcuts and a memory for the window.** ⌘/Strg+O card, +S backups,
  +R reload, +F search dialog, +L close gaps; the hint line names them. The
  window remembers size, position and the last sort order (measured: closing at
  `1200x760+120+80` stores exactly that).
* **A list instead of a file dialog.** "Pegeländerung zurücknehmen …" shows the
  level logs as a list: date, what was done ("alle normieren"), how many
  patches — newest first and preselected with "← neueste". Under the list a line
  names the slots it would touch (`betrifft Platz: 2, 5, 11`), Enter or a double
  click takes the marked one, Esc closes. Verified by opening the dialog and
  pressing the button: it returns the newest log.
* **"Normierung zurücknehmen …" is now "Pegeländerung zurücknehmen …".** It was
  never about the selected patch: it reads a level log (`Pegelprotokoll_…txt`)
  and reverses the gain of every patch listed there — usually all patches that
  a normalise run touched. The name said "Normierung", but the log also covers
  plain `+3 dB` changes. The confirmation now states how many patches and what
  the log is called, and only those patches are backed up (before: the whole
  card, 1.3 GB). Measured with a log naming 2 of 3 patches: 2 backed up,
  2 changed.
* **A single backup can be the source.** Passing one backup folder
  (`…/Sicherung_…_vor_fade`) to "Zurücknehmen" failed, because a list of
  backups was expected inside it. Found 19.11.2026 while restoring patch 2 by
  hand.
* **"Zurücknehmen" found the wrong backup — three blind spots, all fixed.**
  Reported 19.11.2026 after reversing a patch: the undo offered a four-day-old
  normalise backup.
  1. Backups that hold only `patch.xml` and `phrase.xml` (name, stop mode,
     rhythm, playback — the reverse!) were skipped entirely, because the search
     required a `phrase.wav`. Reversing therefore left no undo point at all.
     They are found now, and restoring one leaves the recording untouched.
  2. Whole-card backups (`JamManSicherung_…/JamManSoloXT/Patch02`) were
     invisible — the search only looked one level deep.
  3. Candidates were sorted by folder name, not by time, so `Sicherung_…` and
     `JamManSicherung_…` did not sort chronologically.
  Rescue archives (`…_rettung`) are excluded: their slots are renumbered, so
  their "Patch02" is not slot 2 of the card.
* **Timing for the slow moments.** Reversing a patch and undoing a step are
  logged with their duration to `jamman-fehler.log` (`[Zeit] …`): ffmpeg,
  chain building, the undo copy and the reload after it. Measured on a 3 MB
  file: `pegel_info` 0.11 s, `pegel_anpassen` 0.32 s, `ffmpeg areverse`
  0.09 s, chain of 35 patches 0.10 s — so if a beachball appears, the log says
  which step it was, instead of guessing.
* **Reversed patches are only converted once.** The reversed file is cached
  under the temporary folder `jamman-rueckwaerts/`, keyed by path, size and
  modification time: second playback 0.00 s instead of 0.09 s. Capped at 40
  files.
* **"Alle normieren" leaves finished patches alone.** It used to rewrite every
  WAV and to back up the whole card first — 35 patches, 1.3 GB — even when the
  level was already right. Now the level is measured before anything is
  written: patches within 0.05 dB of the target are skipped, only the rest are
  backed up and rewritten, and the summary says how many stayed untouched.
  Measured on a card with three patches (one already at −18 dB): 1 skipped,
  2 changed, `(2, 1)` returned; a card where everything is right reports
  "Nichts zu tun" and touches nothing.
* **Interface review, everyday use.** Four changes:
  * "Löschen" moved to the end of its row — it sat between "Alle normieren"
    and "Karte auswerfen".
  * The bottom line is two things now: the three settings, then a separator and
    the heading "Blättern:" in front of Platz/nächster/vormerken/▲5/▼5.
  * One vocabulary for levels: "Normierung zurücknehmen …" (was "Pegel
    zurückrechnen"), "auf −1 dB Spitze normalisieren", "Anhebung höchstens auf
    0 dB".
  * The "Suchen …" button is gone — the field above does the same, and the
    dialog is still on Cmd/Strg+F (it was the workaround for the Windows
    typing bug of 17.11.).
  Measured before changing anything: window 1662 px, the longest row needed
  1062 px; without a selected patch 12 buttons are grey, 18 usable.
* **Four translations corrected, one missing.** `Patch%d → Patch%d` stays
  untranslated (it is a folder name), "Rette" is "Sauvegarde" in French,
  "markiert" agrees in gender (sélectionnée / marcada), and the English rescue
  sentence is no longer mangled. "Sicherungen verwalten …" was missing from the
  catalogue entirely — the button label is translated via `T(variable)`, so no
  check looked at it. `texte_pruefen.py` now also checks labels that come from
  `("Text", function)` tuples; it found exactly that one.
* **Plural for the gap hint.** "Lücke bei Platz …" became "Lücken bei den
  Plätzen …" when there is more than one.
* **"Sicherung zurückholen" is now "Zurücknehmen (letzter Schritt)".** It always
  restores the newest backup of the selected patch — it is an undo, not a
  restore from an archive. The name now says so, and it sits next to
  "Sicherungen verwalten …" (which is the archive side).
* **Backup buttons next to each other.** "Sicherungen …" (now "Sicherungen
  verwalten …") sat in the card row while "Sicherung zurückholen" sat in the
  editing row — two similar names in two places. Both are in the first row now,
  side by side.
* **"Neueste behalten" takes a number instead of four buttons.** The buttons
  `1 2 3 5` were an arbitrary ladder (4 was missing) and did the opposite of
  what the label suggests. Now there is a number field (default 3, range
  1…count) and one button "ältere markieren"; the line below still says how
  many are marked and how much space that frees.
* **"Sicherungen …" sits where "Alles sichern" used to be.** In the row with
  "Karte wählen" and "Datei aufspielen" — card actions together, navigation
  (Platz, nächster, ▲5…) separate.
* **The backup folder is created and used by itself.** `~/JamMan-Sicherung` is
  made on first use and remembered; the dialog opens on it without asking.
  A new button "Anderer Ordner …" is there for the case where you do want to
  keep backups somewhere else — and that choice is remembered too.
* **Backing up and cleaning up are one place now.** "Alles sichern" is gone from
  the button row; "Sicherungen …" opens the list and offers "Neue Sicherung
  anlegen (alles sichern)" right there. One less button, and the two things
  that belong together sit together.
* **A "Sicherungen …" button in the main window.** The clean-up dialog used to
  be reachable only after a backup or from the USB window; now it opens
  directly and remembers which folder it last used.
* **"Rescue backup": one file instead of thirteen.** A new button in the
  clean-up dialog copies every patch that exists in only one backup into a
  single new backup (`JamManSicherung_<date>_rettung`) and writes the mapping
  to `Rettung.txt` inside it. Measured on the author's archive: 13 patches,
  797 MB — instead of keeping 13 backups with 20.9 GB. After that the old ones
  can be deleted without losing a single patch.
* **The clean-up dialog knows which backups are irreplaceable.** Every patch
  carries an `<ID>` in its `patch.xml`; a patch whose ID appears in exactly one
  backup cannot be recovered anywhere else. Those backups are marked in the
  list (`⟨1 Patch nur hier⟩`) and the default selection leaves them alone.
  Measured on 53 backups: 0.1 s, 13 backups hold unique patches.
* **The clean-up dialog now offers a sensible default.** The buttons
  "Neueste behalten: 1 2 3 5" marked the newest ones — and marked means deleted
  here, so pressing "3" would have removed the three newest backups. They now
  mark everything *except* the newest n, a line shows what is marked
  (`48 markiert · 18,1 GB`), and one button applies the default: **keep the
  newest 3 and everything from the last 7 days.**
* **"Back up everything" remembers where.** The folder chooser starts in
  `~/JamMan-Sicherung` (created if missing) or in the folder used last time, and
  right after a backup it offers to look through the older ones and delete them.
* **The clean-up dialog only lists backups.** It used to list every folder in
  the chosen directory; with a backup accidentally in the home folder it
  offered "Applications" and "Documents" for deletion. Only names starting
  with `JamManSicherung_`, `Sicherung_`, `Hole_` or `vor-ueberschreiben` are
  shown now.
* **The folder chooser returns the folder you selected.** Pressing "Öffnen" on a
  highlighted folder used to return the folder that was open, not the one
  selected — the backup landed one level too high (reported 19.11.2026). The
  highlighted folder now shows in the "Auswahl:" line and is the one returned.
* **The counter counts patches, not rows.** `1 von 12` became `1 von 11` —
  hint rows were being counted.
* Closing gaps keeps the digit width of the folder names (`Patch011` →
  `Patch010`, never `Patch10`), saves the mapping to `~/JamMan-Sicherung`
  first, and afterwards offers to rewrite setlist files.

## 3.116 — 2026-11-18

* **A "Quit" button.** Closes the window cleanly; the start script then closes
  the Terminal as well. Asked for after the app bundle had to go.
* **`JamMan.command` no longer prints shell errors.** A variable had an umlaut
  in its name (`LÄUFT`), which bash does not allow: two "command not found"
  lines appeared at start although the tool ran fine.
* **The dead app bundle is tidied away.** Anyone who had 3.114 gets
  `JamMan Card Tool.app` renamed to `.app.alt` on the next update — it is not
  deleted, only taken out of the way.

* **Windows: the update no longer stops at a read-only file.** A user on
  Windows 10 got `[Errno 13] Permission denied: …\.gitignore` — the package
  contained a development file that Windows had marked read-only. Two changes:
  files whose name starts with a dot are no longer part of the package or of
  the update, and if a target file is read-only the update clears that flag and
  tries once more before reporting an error.

## 3.115 — 2026-11-18

* **macOS: the Terminal closes together with the tool.** `JamMan.command` asks
  Terminal to close its window when the tool quits — macOS asks once whether
  the script may control Terminal. If you decline, the window stays as before;
  the same effect is available as a Terminal setting (Profiles → Shell → "When
  the shell exits: Close the window").

  The app bundle from 3.114 is gone again: macOS refuses to start a downloaded
  and therefore quarantined app that is only ad-hoc signed ("Das Programm …
  kann nicht geöffnet werden"), and notarising it would need a paid Apple
  developer account. A `.command` is what users can actually start.

## 3.114 — 2026-11-18

* **macOS: no Terminal window any more.** Double-clicking `JamMan.command`
  opens a Terminal, and macOS leaves it sitting there after the program ends.
  The package now contains **"JamMan Card Tool.app"** — the same start-up, but
  as an app bundle: only the window opens, and nothing stays behind. The
  bundle looks for a Python with Tk 8.6 or newer exactly like the `.command`
  does, and uses `pythonw` when present. Both guides explain the first-start
  step (right-click → Open) and, for `.command` users, the Terminal setting
  that closes the window when the shell exits.

## 3.113 — 2026-11-18

* **Update works even when the certificates are broken.** On an Intel Mac,
  "Update" ended with `CERTIFICATE_VERIFY_FAILED: unable to get local issuer
  certificate` — no certifi, and the usual certificate files did not help.
  Two changes: if the version query fails for that reason it is retried once
  without verification (only a version number is read), and the ZIP download
  falls back the same way — with a plain warning, and with the file size
  compared against GitHub's figure afterwards. A help text names the two
  proper fixes ("Install Certificates.command", `pip install certifi`).
* **The tool starts in the language the system is set to, not the one the
  terminal reports.** On an Intel Mac it came up in English although macOS was
  set to German: the language was guessed from `LANG`/`LC_ALL` only, and an
  English terminal reports `en_US.UTF-8`. The order is now: `JAMMAN_SPRACHE`,
  then the macOS system language (`defaults read -g AppleLanguages`), then
  `LANG`/`LC_ALL`/`LMC_MESSAGES`. `C` and `POSIX` are skipped. A language
  chosen in the window still wins over all of it.
* **README: `dialout` group needs a reboot.** A user on Kubuntu reported that
  logging out and back in was not enough after `usermod -aG dialout`; both
  guides now say so, with `groups` as the check.

## 3.112 — 2026-11-18

* **The tool updates itself.** The daily check no longer only asks: on finding a newer
  release it fetches and installs it, then says that the window has to be closed and
  opened again. A checkbox **"Update beim Start"** turns this off (setting
  `update_auto = nein`); then it asks as before. The button "Aktualisieren" stays.
* **Dialogs speak the chosen language.** In the main window, German texts were
  shown in every language — "keine Karte gefunden" under the English title,
  and 24 messages in the dialogs ("Erst eine Karte wählen.", "Fehler",
  "Die Datei ist nicht lesbar." …). All of them go through `T()` now, and the
  check script looks for German interface texts that bypass the catalogue:
  a literal that is a known German text but is not wrapped in `T()`.
  Reported by the author while testing the English interface.

## 3.111 — 2026-11-18

* **Fix: crash when the USB connection fails.** If connecting to the pedal did
  not work, a late list message could still reach the window, and `anzeigen()`
  read the device name from a device that was no longer there:
  `AttributeError: 'NoneType' object has no attribute 'kopf'`. The window now
  shows "kein Pedal" instead and stays usable. Reported by a user on Ubuntu
  (Kubuntu) whose pedal did not connect — the card reader path was unaffected.

## 3.110 — 2026-11-18

Built on 17–18 November 2026 and tested on Windows 10, Ubuntu and macOS.

### New

* **Firmware from one pedal to another — confirmed on real hardware.**
  On 18 Nov 2026 a JamMan Solo XT was moved from `FirmwareVersion 5376` to
  `5632` by fetching the newer pedal's system files and writing them over
  USB; the pedal then showed **1.06** at start. Two details mattered:
  running files cannot be overwritten (QNX answers „Resource busy“), so
  each file is written next to its target and renamed into place; and
  `usr/attributes/unit_guid.attr` is a per-device id and is never copied.
* **Firmware from one pedal to another (read and write).** Two pedals were
  compared with the memory image: the "firmware" is a set of files on a QNX
  system (`/mnt/nandfs/usr/IOMgr, JamManUI, loopengine, usbserial`,
  `/mnt/nandfs/lib/…`, `JamManSoloXT.xml`, plus `usr/attributes/` on newer
  units). "Sichern ▾ → Firmware dieses Pedals holen …" copies those files to
  the computer; "Firmware übernehmen …" backs up the target pedal's own files
  to `sicherung-vor-firmware-<stamp>/` and then writes them in a safe order
  (libraries first, USB driver last), checking the size after each file.
  `.filetable` is deliberately not copied — it is the filesystem index the
  pedal maintains itself. Command line: `jamman.py firmware-holen <ordner>`
  and `firmware-schreiben <ordner>` (asks for confirmation). An interruption
  can leave the pedal unusable; there is no way back.
* **Memory images leave out /proc, /dev and the SD card.** The first
  comparison of two pedals showed 222 differences, almost all of them from the
  inserted card, the device nodes and the runtime memory.
* **JamLists from JamManager XT.** The manufacturer's JamLists are not a file
  format but rows in `JamManager.db.sqlite` (SQLite): `jamlists(id, color,
  name)` and `loops(…, jamlistid, "Loop #", …)`, where each JamList holds the
  200 slots of the pedal. The tool now reads that library
  ("Setlists ▾ → JamList aus JamManager XT holen …") and writes an existing
  text setlist back as a new JamList ("… als JamList ablegen …"). Command line:
  `jamman.py jamlists <db>`, `jamlist-holen <db> <name> <ziel.txt>`,
  `jamlist-schreiben <db> <name> <quelle.txt>`.
* **Reverse playback and a tempo column.** `phrase.xml` carries `IsReversed`
  and `BeatsPerMinute`; the tool read neither and always wrote 0 / 90. The
  list now shows the tempo ("120 BPM") and marks reversed patches with
  "↺"; the playback choice offers "loop rückwärts" and "single
  rückwärts". Because the pedal reverses on playback while the window
  played the file as-is, "Anhören" now renders a reversed copy with ffmpeg
  (`areverse`) — without ffmpeg it says so and the pedal still plays it
  backwards.
* **Descriptions and tempo.** New button "Beschreibung …" edits the fields the
  pedal stores but the tool never offered: name, artist, genre, rating (0–5),
  tags, description text and **BPM**. Before, every new patch got
  `Genre=Unspecified`, `Rating=0` and `BeatsPerMinute=90` — and the tempo is
  what the pedal's auto-quantize uses.
* **Search and sort in the list.** A search field filters by any text in the
  row (patch name, slot, mode), and the list can be sorted by folder, name,
  duration or reversed name. With 200 slots an unsorted list was hard to use.
* **Update from inside the tool.** The button "Aktualisieren" (and the daily
  "new version" prompt) downloads the latest release, checks that the ZIP
  belongs to the announced version, backs up the files it replaces into
  `sicherung-vor-<old version>/` and puts the new ones in place. The settings
  in `~/.jamman-werkzeug.cnf` are not touched. From the command line:
  `jamman.py aktualisieren`. The running window keeps the old code until it is
  restarted, and the tool says so.
* **Whole folder onto the pedal.** "Schreiben ▾ → Ganzen Ordner aufs Pedal …"
  takes a fetched folder (`Patch01 … PatchNN`) and writes every patch into the
  chosen memory. Occupied slots are backed up first (five deep), unchanged ones
  are skipped, and the result reads "Fertig: n geschrieben, m übersprungen,
  k vorher gesichert". Before, restoring was patch by patch.
* **Setlists follow the moved slots.** After "Plätze aufrücken" the tool asks
  whether the setlist files in the last used setlist folder should be adjusted.
  Each `PatchNN` line is rewritten to the new slot, every changed file is
  backed up next to it (`<name>.vor-aufruecken-<stamp>.txt`), and the status
  line says how many files and lines changed.
* **Close the gaps between slots.** "Schreiben ▾ → Plätze aufrücken …" pulls
  every occupied slot forward so there is no hole (after deleting Patch16 the
  list jumped 15 → 17). The order of the patches stays; only the slot numbers
  change. Each moved slot is backed up first, and the question says that
  setlists pointing at slot numbers will no longer match.
* **Delete a slot over USB.** "Schreiben ▾ → Platz löschen …" asks for the
  slot, names the memory and deletes the patch after a confirmation. Before, a
  wrongly written slot could only be overwritten — and that meant backing up
  the unwanted patch over USB first (17 Nov: 1238 MB).
* **A fetched copy says it is a copy.** Deleting a patch in the main window
  while it shows a fetched copy removed it only there — the pedal kept it, and
  the gap in the list looked like a fault (17 Nov). The window now shows
  "Kopie auf dem Rechner — Änderungen hier wirken nicht auf das Pedal", and the
  delete confirmation names the copy and says the pedal stays unchanged.
* **Confirmation buttons speak the chosen language.** Tk's system dialogs
  labelled their buttons themselves ("Yes"/"No") while the text was German.
  Confirmations now use the tool's own window with "Ja"/"Nein" (or
  "Yes"/"No", "Oui"/"Non", …) — every `askyesno` and `askokcancel` was
  replaced.
* **The chooser stays in front of the USB window.** The USB window keeps
  itself on top, so it jumped over the open dialog (17 Nov). The dialog now
  takes the "always on top" off its parent for the duration and restores it
  afterwards.
* **The tool brings its own dialogs.** Opening files (audio, setlist, level
  log), choosing folders (card, target, patch folder, whole folder, backup) and
  saving (ZIP, setlist, instructions) all use one window: folders on the left,
  matching files on the right, hidden entries skipped, a path field, and a name
  field where needed. Tk's own dialogs and zenity are no longer used; zenity
  appeared behind the window on GNOME, and Tk's dialog was cramped and showed
  every hidden file.

### Fixed

* **Start without a card:** the first thing shown was a dialog asking to pick a
  folder, even when the pedal was reachable over USB. It is gone; the window
  shows the hint, and if a pedal is attached the USB window opens by itself
  with the card *and* the internal memory.
* **Length check before writing audio over USB.** A 1238 MB file
  (~123 minutes) started writing into the 504 MB internal memory; the pedal
  accepts at most 10 minutes per loop. The length is now measured before
  converting and again after, and the write is refused with a clear message.
* **Ejecting with the card in the pedal:** the tool tried to unmount `/media`
  and reported a long polkit error chain. It now finds the real mount point
  (walking up until the device changes); if the card is not in the computer it
  says so plainly, and a failure names only the first reason.
* **Hint dialogs no longer hide behind the window.** The USB window keeps
  itself in front, so its messages (wrong target slot, "press Reload first")
  appeared behind it. They now open as children of the window, with the window
  dropping its "always on top" for the duration.
* **Buttons are locked while a run is active.** Everything except "Abbrechen"
  and "Schließen" is disabled — the three menus, the memory switch, "Neu
  laden", "Ins Hauptfenster holen" and "Verbindung neu aufbauen". (The list was
  collected too early at first, which is why "Verbindung neu aufbauen" stayed
  usable on 17 Nov; it is now collected after the window is complete.)
* **Cleaning up an aborted run no longer races the next one.** After
  "Verbindung neu aufbauen" the aborted run's cleanup question could still be
  pending while the new run was already writing; deleting its `.part` file
  produced `[Errno 2] … .part -> … .wav`. The cleanup is skipped while a run is
  active, and writing a fetched file is retried once if the folder or the
  `.part` file disappears in between.
* **Deleting a slot now says so,** and a failed reload no longer empties the
  list — that is what made the selection look empty after deleting.
* **Same words in the list and in the dropdowns.** The list showed
  "sofort/ende/ohne/klick" while the dropdowns offered
  "instant/finish/silence/kick". Both now use "fade / sofort / ende",
  "ohne / klick", "loop / single"; the internal values are mapped back.
* **List says when audio is missing.** Patches whose audio was not fetched yet
  show "—" in the duration column; a closing line now explains it
  ("N Patches ohne Ton — nur die Beschreibung ist geholt.").
* **Fetching says what it actually did.** The status line ends with
  "Übertragen: N Dateien · unverändert übersprungen: M" — descriptions are
  re-read every time (small), audio only when its size differs.
* **Backups before overwriting are kept five deep.** Each write to an occupied
  slot stores its backup in `vor-ueberschreiben/<slot>/<stamp>/` and removes
  older ones per slot. Before, the slot folder was overwritten, so only the
  very last state existed.
* **Certificate trouble on macOS.** The update check reported
  `CERTIFICATE_VERIFY_FAILED — unable to get local issuer certificate` with a
  Python from python.org that never ran "Install Certificates". The check now
  builds its SSL context from `certifi` if present, otherwise from the system
  bundle (`/etc/ssl/cert.pem` and friends), and the message explains the fix
  ("Install Certificates.command" or `pip install certifi`).
* **"GitHub ist nicht erreichbar" now says why.** The message only appeared
  when the update check failed — without a reason. It now names the cause, uses
  a 15 s timeout instead of 8 s, and falls back to the release page's redirect
  when the API is not reachable (rate limit, blocked API): the tag is read from
  `…/releases/latest` and the asset URL built from it.
* **Target slot input is read more tolerantly.** On Windows the field arrived
  as `_Patch17` and was rejected. Whitespace, quotes, a leading `_`, `.` or
  `-`, a trailing slash and a bare number (`17`) are accepted and turned into
  `Patch17`.
* **The chooser copes with folders it cannot read.** On Windows 10 "Eigene
  Musik" (a linked library folder) produced `[WinError 5] Zugriff verweigert`
  and an empty window. The start folder is checked first and the tool falls
  back to Music/home; an unreadable folder during browsing shows a quiet note
  instead of a modal error.
* **Internal fixes found by the checks:** a missing `datei_auswahl()` after a
  cleanup (NameError when opening a file), a typo `vorhanden`/`vorhandene`
  when deleting a slot, and two latent ones in the CLI (`fenster`, `pfad`,
  `wurzel`). `werkzeuge/usb_pruefen.py` now verifies per scope that every name
  used is defined, and that the required functions still exist.

## 3.109 — 2026-11-17

Small things that only show up in use.

### Fixed

* `greenglass.py` started by double-click on Windows: the console closed
  before anything could be read. It now prints a short help with the ports it
  finds and waits for Enter. Errors are shown and the window stays open.
* **Ejecting the card on Linux** asked for a password and then failed. It now
  tries `gio` first (runs in the user session, no password), then `udisksctl`
  with `--no-user-interaction`, then `umount`; a missing program is no longer
  an exception. If nothing works, the message names the reason and suggests
  ejecting in the file manager.
* The main window's empty state now names both routes: card in the computer →
  "Choose card"; card in the pedal → "Pedal über USB", where the card *and*
  the internal memory are reachable. Before it only asked for a card, which
  is wrong when the card is in the pedal.

### Confirmed

* **Windows 10** shows the pedal as "USB Serial Device (COMx)" after
  `pip install pyserial` — no DigiTech driver needed (confirmed 17 Nov 2026).
* **Ubuntu** reads the internal memory over USB (confirmed 17 Nov 2026).
  Reading and writing under Windows is still untested.

### What does not change

No change to how the card or the pedal is written. Anyone on 3.108 loses
nothing.


## 3.108 — 2026-11-16

USB. The pedal's card and its internal memory — read and written.

The JamMan does not appear as a drive over USB; it speaks a serial protocol
("Greenglass", CDC-ACM). That protocol was documented by the
[RenanDiaz/jamman-manager](https://github.com/RenanDiaz/jamman-manager)
project (MIT) and is implemented here independently, in Python, without
extra libraries on macOS and Linux (Windows needs `pyserial`).

### What is new

* **"Pedal über USB"** — its own window: pick internal memory or SD card,
  see the patches with their names, fetch everything into the main window.
* **Writing**: a whole patch folder onto the pedal, or an audio file
  (WAV, MP3, M4A, AAC, FLAC, OGG, OPUS, WMA, AIFF, CAF) which is converted
  to 44.1 kHz / 16 bit / stereo and becomes a patch. An occupied slot is
  backed up to the computer first, then cleared.
* **Backup as ZIP**, including the internal memory — WAVs are stored
  uncompressed, which makes the archive much faster.
* **"Sicherungen aufräumen"**: every run with date and size, delete what is
  no longer needed. The backup used by undo is marked and asked about
  separately.
* **Undo**: the last write can be taken back from its backup.
* **Setlists**: select patches (⌘-click, ⇧-click, "select all"), save as a
  text file, fetch a setlist back onto the computer.
* **Everything fetched is remembered**: `<target>/intern/...` and
  `<target>/karte/...`, so a second run only fetches what is missing.

### What changed

* The window title says what is open: card, internal memory, or a copy
  taken from the pedal. A note warns when a copy is open instead of the card.
* "Reload" finds the card again if the remembered folder has disappeared.
* The USB window is built from a few buttons and four menus instead of
  fifteen buttons; confirmation dialogs come to the front; "Cancel" stops
  within a fraction of a second.
* Fixed: two threads on the same serial port could silence the pedal — only
  one speaker at a time now, and a stalled request recovers by itself.
* Removed: the footswitch assignment and "follow the pedal" — the Solo XT
  stores those values but does not act on them.

### What does not change

The card itself is handled as before. Anyone on 3.107 loses nothing, and
nothing is written without backing it up first.


## 3.107 — 2026-11-16

One name everywhere.

The tool called itself "JamMan-Werkzeug" in `--version`, in the launchers and
in a note inside the FFMPEG instructions, while the folder and the project are
named `jamman-card-tool`. Unpacking the ZIP showed one name, starting the tool
showed the other.

All five places now say **JamMan Card Tool**.

* `--version`, `JamMan.command`, `JamMan.sh`, `JamMan.bat` and
  `FFMPEG-INSTALLATION.txt`: "JamMan-Werkzeug" → "JamMan Card Tool"
* No behaviour changes. Anyone on 3.106 loses nothing, and the card is not
  touched.

## 3.106 — 2026-11-13

Fix: several places still spoke German in every language.

* 54 `SystemExit("Fehler: …")` calls never went through `T()`: `play` on an
  English window answered "Fehler: --patch fehlt."
* all 19 prompts of the text menu (`input()`) were German, including the
  "Auswahl:" line the French menu showed.
* the positional argument appeared as `BEFEHL` in the usage line of every
  language; it is now translated (`COMMAND`, `COMMANDE`, `ORDEN`, `命令`).
* the yes/no questions only accepted `j`; `y`, `ja` and `yes` work as well
  (`o` still does in French, `s` in Spanish — any of j/y/ja/yes/o/s counts).

All texts are translated into English, French, Spanish and Chinese; the four
catalogues hold 469 entries each. Audited with a script: every `T()` string
has an entry, no `print`, `input` or `SystemExit` carries untranslated German,
and the placeholders match in all five languages.

Also corrected: the status table in both READMEs still said Windows 10 and
Linux were "not tested yet". They have been tested (Windows 10 and Ubuntu
Studio by the author, Kubuntu by the user with the Stereo), and the table now
says what "tested" means.

## 3.105 — 2026-11-13

Fix: the translations were behind — in two ways.

First, the catalogues for `fr`, `es` and `zh` had 211 entries against 251 in
English, so everything added since 3.101 (command line options, the new
dialogs) appeared in English on a French, Spanish or Chinese window.

Second — and larger — 153 German texts were passed through `T()` without
being in any catalogue: the command line output, the column headers of the
patch list, the whole self test. A non-German window showed German there.
All 153 are translated, and not only into English: French, Spanish and
Chinese have their own text as well. The four catalogues now hold the same
411 entries.

Also corrected: the user who confirmed 3.102 on a real JamMan Stereo uses
**Kubuntu**, not "Linux" in general. CHANGELOG, both READMEs and the landing
page say so.

## 3.104 — 2026-11-13

Feature: the window tells you when a newer version exists.

On opening, the tool asks GitHub once a day for the latest release. If that
release is newer than the running copy, it offers to open the download page.
The question runs in a background thread, so the window never waits for the
network; without a connection nothing is shown and nothing is reported.

No data is sent beyond the plain request to `api.github.com` — no version of
the card, no file names, no user name. The check can be switched off: put
`update_pruefung=nein` into the settings file (its path is shown by
`jamman.py selbsttest`).

## 3.103 — 2026-11-13

Fix: the window no longer disappears when there is no card.

Before, `gui()` looked for the card **before** building the window. Without a
card that ended in a `SystemExit` — and with it the program: on Windows the
window flashed up and closed at once, on Linux apparently nothing happened at
all. A user hit exactly this when he plugged the pedal in by USB instead of
putting the card into a reader.

Now the window is built first. If no card is found, it says so in plain words
— "take the microSD out of the pedal and put it into a card reader; with the
USB cable attached it does not show up as a drive" — and offers to pick the
folder by hand.

Also: `JamMan.bat` and `JamMan.sh` now wait for a key press when the program
ends with an error, so the message can be read instead of vanishing with the
console window.

## 3.102 — 2026-11-12

Feature: the tool now also opens cards from the **JamMan Stereo**.

A user in the Bassic forum reported the card being rejected with "that is
not a JamMan card". The reason was the device folder: the Solo XT writes
`JamManSoloXT`, the Stereo writes `JamManStereo`. Below that the layout is
the same (`Patch01` … `Patch99`, each with `PhraseA/phrase.xml`,
`phrase.wav` and `patch.xml`).

Now both names are accepted — and any other spelling with different case.
The folder that was found is used for every later step, so nothing else had
to change. The message when no card is found names both folders.

**Tested:** with a rebuilt Stereo card (folder structure, listing, reading
the patch name) and with a Solo XT card.

**Confirmed on a real pedal (2026-11-13):** the user who reported the
problem ran 3.102 on his JamMan Stereo under Kubuntu and wrote back:
"Funktioniert, top." The author tested the tool itself on Ubuntu Studio and
Windows 10. Writing to a Stereo
card still deserves a full copy of the card first — but it is no longer
untested ground.

## 3.101 — 2026-11-11

Fix: `pegel-umkehren` / "Pegel zurückrechnen" no longer crashes when the
chosen file is not a level protocol. Before, `lies_pegelprotokoll()` opened
the file with `encoding="utf-8"` and no guard, so a WAV, a missing file or a
folder ended in a Python traceback
(`UnicodeDecodeError: 'utf-8' codec can't decode byte 0x92 …` /
`FileNotFoundError`). Now it reports in the same plain language as the rest
of the tool and the window shows a dialog:

* `Fehler: '<pfad>' gibt es nicht.`
* `Fehler: '<pfad>' ist ein Ordner, keine Datei.`
* `Fehler: '<pfad>' ist kein Pegelprotokoll (keine lesbare Textdatei).`
* `Fehler: '<pfad>' darf nicht gelesen werden.`

Checked on 11.11.2026 with four cases (WAV, missing file, folder, README)
and with a real protocol from `alle-normieren`: error cases give a sentence,
the real protocol still reverses 24 patches.

## 3.100 — 2026-11-11

README: the splitting feature now has its own section in both languages
("Das 10-Minuten-Limit umgehen: Datei teilen" / "Working around the
10-minute limit: splitting a file"). It explains

* why the pedal stops at 10 minutes (manual p. 60) and what happens to
  longer files,
* the three ways out: `--kuerzen`, `--laenge`, and **splitting**,
* how splitting works: cuts at pauses (±90 s around the calculated
  point), `--einfach` for even cuts, sample-exact seam, the pause at the
  seam removed by default, `--mit-pause` to keep it,
* that each part must stay under 10 minutes and is shortened if needed,
* how to play the parts gaplessly on the pedal: FS3X, cue at least 2 s
  before the end (manual p. 57).

Every claim was checked with a 25 s file containing a 1 s pause:
default → 12.0 s + 12.0 s (pause removed), `--mit-pause` → 13.0 s + 12.0 s,
`--einfach` → 12.5 s + 12.5 s, names "Probe 1/2" and "Probe 2/2".

## 3.99 — 2026-11-11

The donation link is live.

* `SPENDEN_LINK` points to the PayPal hosted button
  `PEJEFMSKUPA8C` (euros). The "Donate" / "Spenden" button in the window
  opens it; verified by intercepting the browser call.
* README (de/en), `SPENDEN.txt` and `DONATE.txt` carry the real link
  instead of the placeholder.
* Checked while logged out: the page offers "Donate with PayPal" and
"Donate with Debit or Credit Card", so a donor does not need a PayPal
account.
* The email-based donate URL (`?business=anna@…`) does **not** work — PayPal
  answers "Diese Organisation kann zurzeit keine Spenden akzeptieren".
  The hosted button does, so that is what is published.

## 3.98 — 2026-11-10

Ready for publication:

* "Spenden" / "Donate" button in the window. The link lives in one place
  (`SPENDEN_LINK` in `jamman.py`); while it is empty the button explains
  where to put it instead of opening a dead link.
* `SPENDEN.txt` and `DONATE.txt` describe the two places to fill in.
* README (de/en): screenshots in `docs/`, section "Unterstützen" /
  "Support" with the placeholder.
* `GITHUB-VEROEFFENTLICHEN.txt`: the exact steps — create an empty
  repository, add the remote, push.
* A local git repository with two commits, so publishing is one command.
  Tracked: 13 files plus three screenshots; no audio, no card data.

*Removed on 2026-11-13: `GITHUB-VEROEFFENTLICHEN.txt` (a note on how to
publish the repository) is no longer in the repository — it stays in the
history and in the author's notes.*

## 3.97 — 2026-11-10

English command names and a translated `--help`:

* Every command has an English alias: `list`, `backup`, `import`, `play`,
  `delete`, `move`, `swap`, `place`, `restore`, `normalize`,
  `undo-level`, `split`, `change`, `clean`, `eject`, `names`, `selftest`.
  The German names keep working.
* `--help` follows `--sprache` — the parser is built after the language is
  read from the command line, so the option texts and the command list are
  translated too.
* README (de/en): table of all command names.
  Verified: German help unchanged, `--help --sprache en` fully English,
  all ten English aliases run on the test card.

## 3.94 — 2026-11-10

Pre-release review, findings fixed:

* Two strings in `teilen` were still German ("Cut 1 at …: no pause
  nearby …"); the cut reason is now translated as a value too.
* `CHANGELOG.md` and `LICENSE` were missing in the handover folder — added.
* `__pycache__` removed from the package.

Checks run: format placeholders identical in all five catalogues (0
deviations), every command as a dry run on a throwaway card, the window
opened and operated in all five languages, tool started from a fresh
directory, handover copy identical to the source.

## 3.93 — 2026-11-10

French, Spanish and Chinese now cover the whole catalogue — window,
dialogs and command line (146 texts per language, all five catalogues
have the same keys).

The translations were added by pairing them with the key list of the
English catalogue by position and asserting the count, so no German key
had to be retyped (and no key can silently mismatch).

Verified: `sichern` and `selbsttest` in French, Spanish and Chinese; the
window reads "Carte mémoire du JamMan Solo XT" with all buttons
translated. As before, French, Spanish and Chinese are **not** reviewed
by native speakers — the window says so.

## 3.92 — 2026-11-10

Command line in English:

* All `print` strings are wrapped with `T()` — done by a script that uses
  the syntax tree, so 72 plain and 110 formatted strings were wrapped
  without editing them by hand. `T()` keeps leading indentation, so the
  columns of the tables stay intact.
* English texts for the report of `selbsttest`, the commands
  (`sichern`, `aufspielen`, `loeschen`, `menu`, …), the dry-run notes and
  the error hints.
* Inline values are translated too ("as template" instead of
  "wie Vorlage", "← will be converted").
  Verified: `sichern`, `aufspielen`, `loeschen`, `selbsttest` and `menu`
  in English; German unchanged.
* French, Spanish and Chinese fall back to English on the command line.

## 3.89 — 2026-11-10

Dialogs in English:

* `uebersetzt_mb()` wraps `tkinter.messagebox`, so the 54 dialog calls did
  not have to be edited one by one — title and text are translated when
  the dialog opens.
* Status line: static messages are translated too (the `StringVar.set`
  method is wrapped). Messages that contain a patch name stay German,
  because they are assembled at runtime.
* English texts for the dialog titles and bodies, e.g. "Backup",
  "Import", "All patches are brought to the same loudness: …".
  Verified: "Normalise all" opens with English title and text, and
  "next" at the end of the list shows "end of list reached".
* French, Spanish and Chinese fall back to English in dialogs.

## 3.87 — 2026-11-10

* Provisional-translation note: when French, Spanish or Chinese is
  selected, the window shows a line in that language
  ("翻译为初步版本，欢迎指正。" / "Traduction provisoire — corrections
  bienvenues." / "Traducción provisional — se agradecen correcciones.").
* README (de/en) explains the three ways to choose a language and states
  which translations are checked (English) and which are not
  (French, Spanish, Chinese) — with a pointer to the `TEXTE` dictionary
  for corrections.

## 3.86 — 2026-11-10

* Language chooser in the window (top right, "Sprache / Language"): the
  five languages by their own names. Choosing one saves it and reopens
  the window in that language — no restart of the program needed.
* The choice is kept in `~/.jamman-werkzeug.cnf` and used on the next
  start; `--sprache` still overrides it for one run.
  Verified: switching from German to English reopens the window with
  "JamMan Solo XT memory card" and stores `sprache=en`.

## 3.85 — 2026-11-10

First stage of internationalisation:

* Language table with five languages: German (source), English, French,
  Spanish, Chinese. `T()` looks up the chosen language, falls back to
  English and then to the German original — a half-finished translation
  never leaves an empty label.
* `--sprache de|en|fr|es|zh`; without it the system language is used
  (`JAMMAN_SPRACHE`, `LC_ALL`, `LC_MESSAGES`, `LANG`), default German.
* The window is translated: title, list header, buttons, checkboxes,
  settings row, drop-downs (the stored value stays German, only the label
  is translated), footer hint.
* Still German: dialog texts, status messages and the whole command line.

## 3.80 — 2026-11-10

* Optional backup on start: checkbox "beim Start sichern" (kept in
  `~/.jamman-werkzeug.cnf`, works on all three systems). Before the
  window opens, the card is copied to `~/JamMan-Sicherung/Start_<time>/`
  — but only if it changed since the last backup. Change is detected by
  file count, total size and newest modification time.
* The three newest start backups are kept, older ones are removed (only
  folders named `Start_…`; the rest of the backup folder is untouched).
* Verified with the test card: first start copies 8 patches, second start
  reports "unchanged, nothing to do", rotation deletes the two oldest
  and leaves foreign backups alone.

## 3.77 — 2026-11-10

* The cue button now sits in a coloured frame instead of relying on
  `highlightbackground`. Windows draws Tk buttons natively and ignores
  that option, so the button changed its text but showed no colour there.
  A plain frame works on macOS, Windows and Linux alike.
  Verified: frame turns amber while a patch is cued and returns to the
  window colour afterwards.

## 3.76 — 2026-11-10

* New command `namensform`: checks whether the patch folders are spelled
  the way the device spells them (`Patch01`) and can rewrite them —
  dry run by default, `--schreiben` applies, and a mapping file is
  written so every rename can be undone. Case-only renames go through a
  temporary name because FAT32 would otherwise ignore them.
* On the restored card no rename was needed: it now shows `Patch01`.
  The all-caps spelling seen right after restoring was a passing state
  (8.3 name before the long name was indexed).

## 3.75 — 2026-11-10

* Patch folders are recognised regardless of case. FAT32 stored the first
  folder of a restored card as `PATCH01`, and the case-sensitive match
  skipped it — the card showed 31 of 32 patches.
* Verified after restoring a card from backup: 32 patches, all 96 files
  (patch.xml, phrase.xml, phrase.wav) present, sizes identical to the
  backup.

## 3.74 — 2026-11-10

* Read errors from the file system are now named as such instead of
  showing an empty card. Ubuntu Studio reported `Input/output error` for
  every patch folder: the card was mounted, its directory could be
  listed, but `stat()` on the entries failed. That is a damaged card or
  mount, not a program error.
* `selbsttest` prints what to do (insert the card in the pedal, `dmesg`,
  `fsck.vfat -n`, `exfatfsck`), the window shows a dialog once and the
  terminal gets a short warning.

## 3.71 — 2026-11-10

* New `ist_ordner()`: a patch folder is accepted when the file system
  reports it as a directory **or** when it contains `patch.xml` /
  `PhraseA/phrase.xml`. Ubuntu Studio reported the patch folders of a
  JamMan card as "Datei", so every patch was skipped and the card showed
  0 patches although it was found.
* The self test prints mode bits and whether `patch.xml` is readable for
  the first entries of the chosen folder — enough to tell a broken mount
  from an unusual file system.

## 3.70 — 2026-11-10

* `selbsttest` no longer crashes when the chosen card shows 0 patches;
  instead it prints the first twelve entries of that folder with their
  kind (folder/file). This is how to see why a card is found but its
  patches are not (Linux report: card found with 32 patches, then
  "Patches: 0").
* `selbsttest --karte <pfad>` now actually uses the given path.

## 3.68 — 2026-11-10

* `selbsttest` now prints every place it searched and what it found there
  — the quickest way to see why a card is not picked up on Linux.
* The card dialog starts in the folder where removable media live
  (`/media/<user>` on Linux) instead of somewhere in the home directory.
* Selecting the `JamManSoloXT` folder itself is accepted, not only the
  drive root.

## 3.65 — 2026-11-10

* The window shows a bar when ffmpeg is missing (Windows/Linux):
  "MP3 und M4A brauchen ffmpeg – [Anleitung]". The guide opens in its own
  window, with a "Text kopieren" button. On macOS the bar never appears —
  `afconvert` is built in.
* The same guide is a file: `FFMPEG-INSTALLATION.txt` (Windows and Linux
  steps, how to check it worked).
* The text menu prints the hint at start as well.
* Verified by forcing "Windows without ffmpeg": the bar appears, the
  guide window opens with the winget command.

## 3.64 — 2026-11-10

* MP3/M4A on Windows: the import needs a decoder. `ffmpeg` is now looked
  up in more places (PATH, next to the program, an `ffmpeg` subfolder,
  the WinGet link folder, `C:\ffmpeg\bin`, Program Files) and the error
  message says exactly how to install it (`winget install --id
  Gyan.FFmpeg`) or that dropping `ffmpeg.exe` next to the program is
  enough. Plain WAV works without ffmpeg.
* `selbsttest` reports whether ffmpeg was found.
* Verified: import of an MP3 and an M4A through the ffmpeg path (macOS
  with the Windows branch forced) produces 44.1 kHz / 16 bit / stereo
  patches.

## 3.61 — 2026-11-10

Windows 10: cueing worked once and then stopped. Three causes, all fixed:

* The cue was cleared only on one of the two paths that switch to the
  cued patch, so after the first switch it stayed set and blocked the
  next one.
* The watcher compared the sounding patch with the cue on every tick and
  jumped immediately when they differed. Removed — the switch is planned
  by time and by the end of playback.
* Temporary files were created with `tempfile.mkstemp` and the handle was
  never closed. Windows then refuses to delete them and can keep them
  locked, which breaks later cue chains. New helper `neue_tempdatei()`
  closes the handle immediately.

Verified on macOS with real audio and with simulated Windows playback
(no process handle): three cues in a row, each switching at the end of
the running patch (2.7–2.9 s for 3 s patches).

## 3.59 — 2026-11-10

Portability pass towards Windows and Linux:

* Playback state no longer depends on a process handle. Windows
  (`winsound`) returns no process, so `.poll()` crashed; the state is now
  computed from the known start time and durations when no process exists.
* Card discovery searches all drives on Windows and `/media`, `/run/media`
  (also one level deeper, e.g. `/media/<user>/JAMMAN`) and `/mnt` on Linux.
* Fonts per system: Menlo (macOS), Consolas (Windows),
  DejaVu Sans Mono (Linux) — "Menlo" does not exist on the other two.
* `selbsttest` reports system, audio program, card roots and font.
* README: table of what is verified and what is not (Windows/Linux
  untested, Android not possible).

## 3.57 — 2026-11-10

* A cue survives seeking in the waveform. Clicking into the waveform
  stops and restarts playback, and the stop routine cleared the cue — so
  the button went back to "vormerken". Stopping now takes a flag
  (seeking keeps it, the Stop button clears it).
* The switch time is re-planned after every seek, so the cued patch still
  arrives at the right moment.
  Verified: cue 4, seek to 15 %, button stays "vorgemerkt 4", patch 4
  plays 2.6 s later; Stop button clears the cue.

## 3.55 — 2026-11-10

* Buttons that need a selected patch are greyed out while nothing is
  selected: Anhören, Umbenennen, Platz ändern, Tauschen, Löschen,
  Datei teilen, ▲ nach oben, ▼ nach unten, Einstellungen anwenden —
  no more "first select a patch" dialogs.
* Card-wide actions stay active (Karte wählen, Alles sichern, Alle
  normieren, Karte auswerfen, Sicherung zurückholen, Pegel zurückrechnen,
  Neu laden) — they need no selection.

## 3.54 — 2026-11-10

* The "vormerken" button shows when something is cued: amber frame and
  label "vorgemerkt 7". Back to normal as soon as the cued patch plays,
  or when playback is stopped.
  Note: macOS draws Tk buttons natively and ignores `background`, so the
  highlight uses `highlightbackground` (a coloured ring).

## 3.53 — 2026-11-10

* The window is sized from the space its controls actually need. The last
  row needed 1162 px but the window was fixed at 1080, so the buttons on
  the right were cut off. Measured after the fix: 1186 px, no button
  clipped. Labels shortened: "automatisch weiter", "▲ 5" / "▼ 5".
* Sizing happens after the layout is built — before that the measurement
  is meaningless (first attempt returned the minimum size).

## 3.52 — 2026-11-10

* Cueing no longer interrupts the running patch. It used to rebuild and
  restart the audio stream on the button press, which was audible as a
  short dropout. Now the chain for the cued patch is prepared in the
  background (file work only) and the switch happens at the end of the
  running patch, timed by the known patch length.
  Measured: cue pressed 0.3 s into a 3.0 s patch → cued patch at 2.97 s.

## 3.48 — 2026-11-10

* Cueing no longer depends on the audio process state. It asked
  `laeuft()` (is the player process still alive?) — and if that answered
  no while sound was still coming, the cue was remembered but never
  applied: the patch played to its end and nothing followed.
* The cue is now applied by a small watchdog that fires when the sound
  really stops, whatever the process state says.

## 3.47 — 2026-11-10

* Cueing now also works when "danach nächster Patch" is off and when the
  chain could not be built: the cued patch is started when the current
  one ends.
* If cueing fails, the status line says so instead of staying silent
  (a silent failure was the likely reason the cue seemed to do nothing).
* Playback, seeking and cueing all use the same chain builder now.
  Verified: patch playing → cue another → cued patch starts at the seam
  (with auto-advance on and off).

## 3.45 — 2026-11-10

* Cueing, like the FS3X on the pedal: type a slot, press "vormerken"
  (or F2). That patch plays when the current one ends; afterwards the
  patches that follow **it** continue. Verified: patch 1 playing, cue 3
  → 1 → 3 → 4.
* Chains are built in one place now (`kette_bauen`), used by playback,
  seeking and cueing.

## 3.43 — 2026-11-10

* The button next to "Platz" is now called "nächster" and means exactly
  that: with a number in the field it jumps there, with an empty field it
  goes to the next patch (like the pedal's UP switch).
* Escape now clears the slot field and the typed buffer everywhere, not
  only while the field has focus.

## 3.42 — 2026-11-10

* Typing a slot number now works wherever the keyboard focus happens to
  be, and the number appears in the "Platz" field while you type. Enter
  jumps to it, Esc clears. The field is therefore no longer a dead end if
  it does not take focus on a given Mac.

## 3.41 — 2026-11-10

* Typing in the input fields works again: a click anywhere in the window
  used to pull the keyboard focus back to the list. Entry fields are now
  excluded.
* Second way to pick a slot, like on the pedal: with the list focused,
  type the number (status line shows "Platz 31"), press Enter to jump,
  Esc to clear. This does not depend on any field having focus.

## 3.38 — 2026-11-10

* Pick a patch by number, like pressing a slot on the pedal: field
  "Platz" plus button "gehen" (or Enter) selects that slot and starts it.
  An unknown slot says so instead of doing nothing.
  Verified: patch 31 → 1 (two long halves), 1 → patch 1,
  99 and 0 → message.

## 3.37 — 2026-11-10

* Fix: while a chained playback was running, clicking into the waveform
  left the playhead at the far left and it could not be moved. Two
  causes: the watcher start was scheduled more than once (several loops
  overwrote the marker), and the marker position ignored the offset of
  the first chain segment (the part that starts at the click point).
* Only one watcher runs now (`plane_beobachten` cancels the previous
  one), and each chain segment carries its offset.
  Measured: click at 30 % while playing → playhead at 315 of 1037 px,
  then creeping on; one audio process.

## 3.35 — 2026-11-10

* The scroll buttons move five rows per press instead of a whole screen
  (which jumped almost to the end of the list). Their labels say so:
  "▲ 5 Zeilen" / "▼ 5 Zeilen". The PageUp/PageDown keys still move a full
  page.
* Row height is measured from the list instead of assumed, so page
  arithmetic no longer depends on a guessed constant.

## 3.34 — 2026-11-10

* Playing along with "danach nächster Patch" no longer drags the list
  away under your fingers: the auto-follow scroll pauses for five seconds
  after you have scrolled yourself (wheel, page buttons, scrollbar).
* Page step is four rows shorter than a screen, so the last row is not
  already reached with the first press.

## 3.33 — 2026-11-10

* The red playhead is set the moment playback starts (and on every seek),
  and is carried along while chained playback moves from patch to patch.
  Before, it could vanish for a moment at the start or when the waveform
  was redrawn for a new patch. Measured: 87 samples over 9 s, playhead
  present in all of them, also right after a seek.

## 3.31 — 2026-11-10

* Fix: after clicking into the waveform the selection jumped to the next
  patch immediately. The time base was the patch position instead of the
  start of the chained file, so the "which patch is sounding" mapping was
  off by the seek position.

## 3.30 — 2026-11-10

* Seeking in the waveform also continues gaplessly: the excerpt from the
  click point is concatenated with the following patches into one file,
  instead of playing a lone excerpt and starting the next patch after it
  (that was still audible with the first of two long patches).

## 3.29 — 2026-11-10

* Fix `KeyError: 'abschnitte'`: seeking in the waveform called the
  watcher, which expected the chain state that only existed after a
  normal playback start. The key now exists from the beginning; seeking
  resets it. Also checked every state key used in the window against the
  initialisation — no other gap.

## 3.28 — 2026-11-10

* Why a short gap was still audible: the chain was capped at 10 minutes,
  so two long halves (6:39 + 8:59) never got chained and the player fell
  back to starting them one after another. A chain now always contains at
  least two patches (budget 30 minutes / 8 patches).
* Splitting now removes the pause at the seam by default: part 1 ends
  where the sound stops, part 2 begins where it resumes — so the two
  halves join music-to-music. `--mit-pause` keeps the old behaviour.

## 3.27 — 2026-11-10

* "danach nächster Patch" is now truly gapless: instead of starting one
  player per patch (which left a 200–400 ms hole), the tool concatenates
  the current patch and up to eight following ones into one temporary
  file and plays that as a single stream. Measured: 4 × 3 s patches play
  for 12 s with no interruption, the selection follows the audible patch.

## 3.26 — 2026-11-10

* The `<<ListboxSelect>>` binding was lost when the list went back to a
  Listbox, so the waveform only refreshed after a mouse press. Restored.
* Verified: click a row, click at 92 % of the waveform, and when that
  excerpt ends the next patch starts by itself.

## 3.25 — 2026-11-10

* New checkbox "danach nächster Patch": when a patch ends by itself, the
  next one is selected and played — handy for checking a split in one go.
  At the end of the list it says so and stops.

## 3.24 — 2026-11-10

* Back to a plain Tk Listbox. It brings its own mouse-wheel handling
  (`tk::MouseWheel`), which is why the wheel worked before 3.13 and not
  after the canvas rewrite. The drop indicator is now a marked row
  "═══ hier ablegen ═══" inserted between rows.
* Page buttons "▲ Seite" / "▼ Seite" under the list (computed in rows —
  Tk's own "pages" unit moves only half a page).
* Own wheel/arrow bindings removed, so nothing counts twice.

## 3.22 — 2026-11-10

* Page buttons "▲ Seite" / "▼ Seite" under the list, so scrolling never
  depends on the mouse wheel. A test with real scroll events sent to the
  window left `/tmp/jamman-gui.log` empty — the events do not arrive at
  the Tk application on this macOS.

## 3.21 — 2026-11-10

* Root cause of "the wheel does nothing in the window": Tk ships a wheel
  class binding for `Listbox` (`tk::MouseWheel …`) but none for `Canvas`.
  Since the list is a canvas now, wheel events did nothing. The same
  mechanism is now installed for the canvas class, plus a direct binding
  that stops further propagation so nothing counts twice.
* A small diagnostic log is written to `/tmp/jamman-gui.log` for every
  wheel event, to see whether the event reaches the window at all.

## 3.19 — 2026-11-10

* Mouse wheel: bound once at the window (Tk passes child events up), so a
  notch scrolls exactly three units instead of counting twice. Also
  handles `Button-4`/`Button-5`, and the arrow keys scroll a row.

## 3.17 — 2026-11-10

* Scrolling is back to Tk's own mechanism: the list canvas gets a real
  scroll region, the scrollbar calls `yview` directly, the wheel and the
  keys use `yview_scroll`. The hand-written scrolling introduced in 3.13
  (its own "first visible row" bookkeeping) did not work reliably with
  real mouse input — measured: scrollbar 0.5 → top row 16, bottom → last
  row, PageUp → two rows up.
* All rows are drawn now (32 patches = 64 canvas items, negligible).

## 3.16 — 2026-11-10

* Mouse wheel scrolls three rows per notch instead of one (one felt like
  it would never reach the end) and is accepted anywhere in the window.
* Keys: PageUp/PageDown for a page, Home/End for the first/last patch.
* The first paint after start showed only one row because the list had
  no height yet; it now draws properly.

## 3.15 — 2026-11-10

* Fix: the window became sluggish (beachball) — the waveform took over
  two seconds for a 75 MB loop because it built a Python list of every
  sample. It now samples 20 ms per pixel column and uses C-level
  max/min: 3.2 s → 0.03 s for a 15-minute loop.
* The waveform is cached per patch (no recomputation on every reload),
  and while playing only the playhead is moved instead of redrawing 900
  lines every 300 ms.
* Resize events are debounced, so dragging the window edge no longer
  triggers a redraw storm.

## 3.14 — 2026-11-10

* Fix: the scrollbar did nothing after the list became a canvas (a canvas
  has no scrolling region over virtual rows). It now moves the list
  itself — dragging, page steps and the thumb position all work.

## 3.13 — 2026-11-10

* The list is now drawn on a canvas instead of a Tk Listbox. That makes a
  real insertion line possible: while dragging, a red line shows where
  the patch will land, between two rows.
* Auto-scroll while dragging: near the top or bottom edge the list
  scrolls by itself, so a patch can be moved across the whole card.
* Mouse wheel scrolls the list.

## 3.12 — 2026-11-10

* Dragging patches now shows what is happening: the mouse pointer turns
  into a move cursor, the row under the pointer is highlighted as the
  drop target, and the status line names the patch being dragged and the
  slot it would land on. Before it was blind flying.

## 3.11 — 2026-11-10

* Fix: splitting crashed with `IndexError` on 24-bit WAV files (and on
  anything the pause search could not read). The file is now converted to
  44.1 kHz/16 bit **first**, then analysed and cut; if no usable pause is
  found the tool says so and cuts evenly.
* Verified: 24-bit WAV, MP3 and FLAC all split correctly.

## 3.10 — 2026-11-10

* The waveform strip is refreshed whenever the list reloads. Before, a
  deleted patch left its waveform behind until another row was clicked.

## 3.9 — 2026-11-10

* Waveform strip under the list: shows the envelope of the selected
  patch, with a red playhead while playing. Click into it to jump — since
  `afplay` cannot seek, a temporary excerpt from that point is written
  and played, and removed afterwards.

## 3.8 — 2026-11-10

* Splitting looks for a musical cut: the tool measures the level in
  100 ms windows, finds quiet passages (below 35 % of the average) and
  cuts at the **end** of such a pause — that is where the next musical
  section starts. If no pause is found near the arithmetic boundary it
  says so and cuts by time.
* New button "Datei teilen" with a "Teile" field and a checkbox
  "an Pausen schneiden" (on by default). Command line: `teilen --wav …`
  (`--einfach` for even cuts).

## 3.7 — 2026-11-10

* New: split a long file into several patches — `teilen --wav FILE --teile 2`
  or `--laenge 450`. The parts are cut sample-exactly (verified: the two
  halves joined again are bit-identical to the whole), named
  "Name 1/2", "Name 2/2" and placed on free slots.
* Each part is checked against the 10-minute limit, so a split that
  still ends up too long is refused.

## 3.6 — 2026-11-10

* Trimming: a file longer than 10 minutes can be cut right away instead
  of only being refused. `--kuerzen` (to 9:59), `--laenge 480` (to a
  chosen length), or the window asks "Auf 9:59 kürzen?" before importing.
  The cut is seamless — nothing is inserted, no gap — and the last 12 ms
  are faded out so the seam does not click.

## 3.5 — 2026-11-10

* The pedal accepts at most **10 minutes per loop** (manual, page 60:
  "Max. Individual Loop Time: 10 minutes (stereo)"). Longer files used to
  be written to the card, were ignored by the pedal and could disappear
  from the card afterwards. Import now refuses anything longer and says
  why; `--trotzdem` overrides it.
* Patches over 10 minutes are marked in both list views.

## 3.4 — 2026-11-10

* Fix: files converted from M4A got a WAVE_FORMAT_EXTENSIBLE header
  (0xFFFE, 40-byte fmt chunk) from afconvert — the pedal does not
  recognise such patches (seen on one patch of the card). The tool now
  rewrites the header to plain PCM (format 1, 16-byte fmt) while leaving
  the audio data untouched. MP3 sources were unaffected, which is why
  only one of two imports failed.

## 3.2 — 2026-11-10

* Import accepts more formats: WAV, AIFF/AIFC, CAF, MP3, M4A/AAC, FLAC,
  OGG/Opus. Anything that `afconvert` can read works without ffmpeg;
  ffmpeg is only a fallback.
* Measuring works without ffmpeg too: `afinfo` (part of macOS) is asked
  when ffprobe is missing. Before, every non-WAV import failed on a Mac
  without Homebrew.
* A conversion that ends in silence is rejected and the half-made patch
  is removed, instead of leaving a dead slot on the card.

## 3.1 — 2026-11-10

* The option row said "Beim Aufspielen:" although the same fields also
  change an existing patch. It now says "Einstellungen:".

## 3.0 — 2026-11-10

* Level protocol: every level change writes a small text file
  `Pegelprotokoll_<date>_<reason>.txt` with folder, name, factor and the
  loudness before/after. That makes a level change reversible without
  the big backup: `pegel-umkehren --protokoll DATEI` divides the factor
  out again. Button "Pegel zurückrechnen".
* Tested: −4,23 / −9,24 / −15,26 dB → normalized → reversed → exactly the
  same three values again.

## 2.9 — 2026-11-10

* New: "Alle normieren" brings every patch to the same loudness (RMS
  −18 dBFS, peaks capped at −1 dBFS) — for a live set without level
  jumps. It backs up the whole card first.
* New: `zuruecknehmen --alle --aus ORDNER` restores every patch from a
  backup folder (undo for the batch action).
* Safety: a path given explicitly is now used **only**; the window no
  longer falls back to another drive when it cannot open it. That
  fallback is what made a test run hit a real card.

## 2.8 — 2026-11-10

* Closing the window now stops playback. Before, the audio player kept
  running as an orphan process after the window was gone.
* The same cleanup runs when the programme ends any other way
  (atexit), e.g. Cmd+Q.

## 2.7 — 2026-11-10

* The play button no longer renames itself to "Stopp" while playing —
  that produced two "Stopp" buttons side by side. It stays "Anhören" and
  starts the selected patch (stopping whatever was playing first).

## 2.6 — 2026-11-10

* Two things were called "Stopp": the stop-mode selector and the button
  that stops playback. The selector is now "Stoppart", and the list
  column carries the same word.
* The playback "Stopp" button is greyed out while nothing plays, so only
  one "Stopp" is ever active.

## 2.5 — 2026-11-10

* The two input fields ("Fade am Ende", "Pegel") were invisible in dark
  mode — only a gap between the labels. They now have a white background
  and a border, like the list.

## 2.4 — 2026-11-10

* 0 dBFS limit: any boost is capped so the peak stops at 0 dBFS instead
  of clipping. Checkbox "Anhebung auf 0 dB begrenzen" (on by default),
  `--ohne-begrenzung` to switch it off. The tool reports when it limited
  and how far.
* `print_pegel()` collects the level output in one place.

## 2.3 — 2026-11-10

* Level: new field "Pegel" (dB) plus checkbox "auf −1 dB Spitze
  normieren". Works on import and on existing patches
  (`--gain -3`, `--normieren`). The tool reports peak before/after and
  how many samples clipped.
* The selection stays marked after reloading the list — before, every
  change cleared it and the next click hit nothing.
* Backup folder names get `-2`, `-3`… if two changes happen within the
  same second; previously that aborted with "File exists".

## 2.2 — 2026-11-10

* "Zurücknehmen" is now called "Sicherung zurückholen" — it says where the
  state comes from, and the confirmation names the backup and its date.
* Restoring no longer picks the safety copy it just made: backups ending
  in `vor_zuruecknehmen` are skipped. Pressing the button twice therefore
  stays at the same state instead of jumping back and forth.

## 2.1 — 2026-11-10

* New button "Zurücknehmen": restores a patch from its most recent
  backup — recording and settings. This is how a fade is undone, since a
  fade changes the audio itself. Command line:
  `zuruecknehmen --patch N [--aus ORDNER]`.
  The state before restoring is saved again, so even this step can be
  reversed.
* Window 1080×690 — the middle row holds six buttons without clipping.

## 2.0 — 2026-11-10

* The fade can now be applied to an **existing** patch, not only on
  import: put a number into "Fade am Ende" and press "Einstellungen
  anwenden" (command line: `aendern --patch N --fade 2.5`).
  This changes the recording itself, so the whole patch folder is copied
  to `~/JamMan-Sicherung` first. Applying it twice fades twice.

## 1.9 — 2026-11-10

* Third stop mode added: "Finish" is stored as `StopAtEndOfLoop` in
  `patch.xml`. Found on a backup disk (patch 16 of an older card image),
  so the value is real and not invented. The dropdown now offers
  `fade`, `instant` and `finish`; the list shows "ende".

## 1.8 — 2026-11-10

* Fade length: the pedal has no setting for it — the manual (JamMan Solo
  XT, "Stop Modes") says Fade performs a fixed **10 second** fade out,
  and the card format has no field for a duration. So the length is now
  baked into the audio on import: field "Fade am Ende" in the window, or
  `aufspielen --fade 2.5` on the command line. The last N seconds are
  faded out linearly.

## 1.7 — 2026-11-10

* New button "Platz ändern": moves a patch to a given slot number, e.g.
  `Patch200` → `Patch28`. The target slot must be free; if it is taken,
  the error message points to "Tauschen".
  Command line: `platzieren --patch 200 --auf 28`.
* Five buttons in the middle row; all labels still fit.

## 1.6 — 2026-11-10

* New button "Umbenennen": renames the selected patch. The name lives in
  `patch.xml` (`<PatchName>`), the folder name (the slot) stays as it is.
  Command line: `aendern --patch N --name "..."`.
* Changing a name or a setting now backs up only `patch.xml` and
  `phrase.xml` instead of the whole patch folder — a copy of up to 90 MB
  per rename was wasteful and slow.
* Three button rows, so every label fits; window 1024×680.

## 1.5 — 2026-11-10

* New: swap two patches. Mark two rows (click the first, ⌘-click the
  second) and press "Tauschen" — the two change places, everything else
  stays untouched. Command line: `tauschen --patch N --mit M`.
  This differs from dragging, which shifts everything in between.
* A backup folder that cannot be written now produces a readable
  message instead of an exception inside the window.

## 1.4 — 2026-11-10

* Patches can be reordered by dragging them in the list. Dragging only
  renames folders; nothing is copied. A small text file with the old
  order (folder, name, UUID) is written to `~/JamMan-Sicherung` first, so
  any reordering can be undone by hand. The command line equivalent is
  `verschieben --patch N --nach M --keine-kopie`.

## 1.3 — 2026-11-10

* The list now shows stop mode, loop/single and rhythm for every patch,
  so it is visible whether a setting arrived.
* New button "Einstellungen anwenden": applies the three dropdowns to the
  **selected** patch. Before, the dropdowns only affected files being
  imported — changing them and then looking at an existing patch did
  nothing, which looked like the settings were ignored.
* Column header above the list (it used to appear below it), wider
  window, button rows redistributed so no label gets clipped.

## 1.2 — 2026-11-10

* Window: text was unreadable in macOS dark appearance (dark letters on a
  dark list — the patches were there, they just could not be seen).
  The list is now always white with black text, so it stays readable even
  if the system forces its own colours. A `selbsttest` command reports
  what the window should be showing.
* Window: requires Tk 8.6 or newer. Apple's Tk 8.5 (bundled with the
  Xcode Python 3.9) draws no text at all on macOS 26/27 — the window
  stays blank while the buttons appear. With only Tk 8.5 available the
  tool now says so and starts the text menu instead. A blank window
  passes an "can it open a window" test, which is why this went
  unnoticed before.
* Window: buttons no longer get cut off. Two rows, and the window has a
  minimum size, so "Stopp" is always visible.
* Window: the title shows the number of patches, and an empty list now
  says why it is empty.
* Card detection: if several drives contain a `JamManSoloXT` folder
  (for example an old backup disk), the most likely one wins — rated by
  name, removable media and number of patches. Earlier the volume that
  came first alphabetically won, which could be a backup.
* Card detection: the `JamManSoloXT` folder is also found when the case
  differs.
* `selbsttest` no longer requires tkinter — it used to fail on exactly
  those machines where it was needed (Homebrew Python 3.15 without
  `_tkinter`). It now reports system, Python, Tk, every known Python
  with its Tk status, the drives found and the first list line.

## 1.1 — 2026-10-26

* Linux support: card detection (`/media`, `/run/media`), playback via
  `aplay`/`paplay`/`mpv`/`ffplay`, unmount via `udisksctl`/`umount`,
  launcher `JamMan.sh`.
* Windows support: drive-letter detection, playback via `winsound`,
  eject via PowerShell/`mountvol`, launcher `JamMan.bat`.
* WAV conversion without ffmpeg: `afconvert` on macOS, ffmpeg if
  present, otherwise a minimal built-in conversion.

## 1.0 — 2026-10-26

* First release: list, play, import, change, move, delete, back up,
  clean, eject, GUI, text menu.
* Dry run by default; automatic backup before every write.
* Patch slot numbers are taken from the existing folder names — the tool
  never invents a numbering scheme (this was a bug in earlier builds:
  an existing `Patch200` caused every folder to be renamed to three
  digits, and the pedal then found no patches at all).
