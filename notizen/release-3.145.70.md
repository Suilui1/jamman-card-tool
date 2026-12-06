# 3.145.70 — FAT32 unter Linux wird richtig erkannt

Die Kartenprüfung hat eine im Pedal formatierte Karte unter Linux für falsch erklärt:
Linux nennt FAT32 »msdos«, die Prüfung suchte nur nach »fat«. Jetzt wird die Karte richtig
erkannt — »msdos«, »vfat« und »msdosfs« gelten als FAT, exFAT bleibt ausgenommen.

Außerdem lösen Prüf- und Demo-Karten keine Startsicherung mehr aus: Karten unter dem
Temp-Verzeichnis werden nicht gesichert.

Aus 3.145.69: Größe und freier Platz der Karte werden richtig gemessen.
