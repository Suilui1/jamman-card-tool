#!/usr/bin/env python3
"""Prüft das Werkzeug OHNE Fenster — dieselben Prüfungen wie im Selbsttest.

Gedacht für Rechner, auf denen kein Bildschirm erreichbar ist (SSH, CI, Container):
  · Fassung und Sprachzahl
  · Auslagerung des Sicherungsordners (Verknüpfung, keine, Ziel fehlt)
  · USB-Hilfen (Ziel auflösen, Dateimanager-Sicherheit, Kopie erkennen)
  · Tonprüfungen (acht, inkl. Import)
  · Übersetzungen: Anzahl je Sprache, leere Einträge, deutsche Reste

Aufruf: python3 tools/pruefstand.py      Rückgabe 0 = grün, 1 = Befund
"""
import importlib.util
import os
import re
import struct
import sys
import tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(os.path.dirname(HIER), ".jamman", "jamman.py")


def laden():
    spec = importlib.util.spec_from_file_location("jamman", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman"] = modul
    spec.loader.exec_module(modul)
    return modul


def main():
    j = laden()
    befunde = 0
    print("  Fassung:       %s" % j.FASSUNG)
    print("  Sprachen:      %d (%s)" % (len(j.SPRACHEN), ", ".join(j.SPRACHEN)))

    # 1. Auslagerung
    w = tempfile.mkdtemp(prefix="pruefstand-")
    ziel = os.path.join(w, "platte")
    os.makedirs(ziel)
    link = os.path.join(w, "Sicherung")
    fehlt = os.path.join(w, "Sicherung_fehlt")
    try:
        os.symlink(ziel, link)
        os.symlink(os.path.join(w, "gibt-es-nicht"), fehlt)
        # 13.12.2026: Ist das Ziel nicht eingebunden, sichert das Werkzeug seit 10.12.
        # LOKAL (<pfad>-lokal) und zieht später nach. Der Selbsttest in jamman.py und
        # tools/wurzel_pruefen.py erwarten das längst — hier stand noch der alte Name.
        faelle = [("Verknüpfung", link, ziel),
                  ("ohne Auslagerung", os.path.join(w, "ohne"), os.path.join(w, "ohne")),
                  ("Ziel fehlt", fehlt, fehlt + "-lokal")]
        for name, pfad, soll in faelle:
            ist = j._sicherungswurzel(pfad)
            if os.path.realpath(ist) == os.path.realpath(soll):
                print("  [ok]   Sicherungsordner %s" % name)
            else:
                print("  [FEHL] Sicherungsordner %s: %s statt %s" % (name, ist, soll))
                befunde += 1
    except OSError as f:
        print("  [Hinweis] Verknüpfung nicht möglich: %s" % f)

    # 2. USB-Hilfen
    zahl = 0
    aufgeloest, _ = j.ziel_aufloesen(link) if os.path.islink(link) else ("", "")
    if os.path.realpath(aufgeloest or "") == os.path.realpath(ziel):
        zahl += 1
    if j.im_dateimanager_zeigen(os.path.join(w, "fehlt")) is False:
        zahl += 1
    if (j.ist_kopie(os.path.join(w, "intern", "JamManSoloXT"))
            and not j.ist_kopie(os.path.join(w, "Karte"))):
        zahl += 1
    print("  %s USB-Hilfen: %d von 3" % ("[ok]  " if zahl == 3 else "[FEHL]", zahl))
    befunde += 0 if zahl == 3 else 1

    # 3. Ton
    gut, bericht = j.audiotest(ausgeben=False)
    print("  %s Tonprüfungen: %d ok" % ("[ok]  " if gut else "[FEHL]", bericht.count("  ok")))
    befunde += 0 if gut else 1

    # 4. Übersetzungen
    deutsch = re.compile(r"[äöüßÄÖÜ]")
    for sprache in j.SPRACHEN:
        if sprache == "de":
            continue
        tab = j.TEXTE.get(sprache) or {}
        leer = [k for k, v in tab.items() if not str(v).strip()]
        reste = [k for k, v in tab.items()
                 if isinstance(v, str) and v != k and len(v) > 12 and deutsch.search(v)]
        if leer or reste:
            print("  [FEHL] %s: %d leer, %d deutsche Reste" % (sprache, len(leer), len(reste)))
            befunde += 1
        else:
            print("  [ok]   %s: %d Einträge" % (sprache, len(tab)))

    # 5. Platzwahl beim Aufspielen (4.12.2026, Bitte aus Meldung #5)
    karte = os.path.join(w, "JamManSoloXT")
    for nummer in (1, 2, 3, 5):            # Lücke bei 04
        os.makedirs(os.path.join(karte, "Patch%02d" % nummer, "PhraseA"), exist_ok=True)
    for name, ist, soll in (("Lücke füllen", j.naechste_nummer(karte), "04"),
                            ("am Ende", j.naechste_nummer(karte, am_ende=True), "06")):
        if ist == soll:
            print("  [ok]   Platzwahl %s: %s" % (name, ist))
        else:
            print("  [FEHL] Platzwahl %s: %s statt %s" % (name, ist, soll))
            befunde += 1
    os.makedirs(os.path.join(karte, "Patch04"), exist_ok=True)   # Lücke schließen
    for nummer in range(6, 201):           # alles voll bis 200
        os.makedirs(os.path.join(karte, "Patch%d" % nummer), exist_ok=True)
    try:
        j.naechste_nummer(karte, am_ende=True)
        print("  [FEHL] Platzwahl Grenze: bei 200 belegten Plätzen kommt kein Fehler")
        befunde += 1
    except SystemExit:
        print("  [ok]   Platzwahl Grenze: bei 200 belegten Plätzen kommt ein Fehler")

    # 23.12.2026 (Kartenleser-Test): Liegt Patch200 am Ende, ist aber weiter vorn
    # eine Lücke frei, nimmt »Ganz ans Ende« die erste Lücke statt abzubrechen.
    karte200 = os.path.join(w, "JamManSoloXT-ende200")
    for nummer in list(range(1, 26)) + [200]:
        os.makedirs(os.path.join(karte200, "Patch%02d" % nummer), exist_ok=True)
    ist = j.naechste_nummer(karte200, am_ende=True)
    if ist == "26":
        print("  [ok]   Platzwahl am Ende bei Patch200: erste Lücke 26")
    else:
        print("  [FEHL] Platzwahl am Ende bei Patch200: %s statt 26" % ist)
        befunde += 1

    # 7. Gerätegrenzen (4.12.2026, Meldung #5: der Stereo nimmt 99 je Speicher)
    grenzen = [("JamManStereo", 99), ("JamManSoloXT", 200)]
    for geraet, soll in grenzen:
        ist = j.platz_grenze("/Volumes/JAMMAN/%s" % geraet)
        if ist == soll:
            print("  [ok]   Grenze %s: %d" % (geraet, ist))
        else:
            print("  [FEHL] Grenze %s: %d statt %d" % (geraet, ist, soll))
            befunde += 1
    # Stereo: 99 Plätze belegt → kein 100. Platz
    # (13.12.2026: hier stand ein toter Ausdruck »w2 if False else …« — w2 gibt es nicht,
    # ruff meldete F821. Ersetzt durch das, was wirklich gerechnet wurde.)
    stereo = os.path.join(w, "JamManStereo")
    for nummer in range(1, 100):
        os.makedirs(os.path.join(stereo, "Patch%02d" % nummer), exist_ok=True)
    try:
        j.naechste_nummer(stereo, am_ende=True)
        print("  [FEHL] Stereo-Grenze: bei 99 Plätzen kommt kein Fehler")
        befunde += 1
    except SystemExit:
        print("  [ok]   Stereo-Grenze: bei 99 belegten Plätzen kommt ein Fehler")

    # 8. XML-Vorlagen: der Stereo bekommt sein Format, der Solo XT nicht
    for geraet, versions, origin in (("JamManStereo", True, True),
                                     ("JamManSoloXT", False, False)):
        xml, kennung = j._neuer_patch_xml(geraet, "Probe")
        phrase = j._neue_phrase_xml(kennung=kennung, geraetename=geraet).decode()
        hat_v1 = "<SettingsVersion>1</SettingsVersion>" in xml.decode() and \
                 "<AudioVersion>1</AudioVersion>" in phrase
        hat_origin = "<OriginID>" in phrase
        if hat_v1 == versions and hat_origin == origin:
            print("  [ok]   XML %s: Version 1=%s, OriginID=%s" % (geraet, versions, origin))
        else:
            print("  [FEHL] XML %s: Version 1=%s, OriginID=%s" % (geraet, hat_v1, hat_origin))
            befunde += 1

    # 6. Abgeschnittene Tonspur erkennen (4.12.2026: der Fehler am Solo HD)
    karte2 = os.path.join(w, "JamManSoloXT-kurz")
    ordner2 = os.path.join(karte2, "Patch01", "PhraseA")
    os.makedirs(ordner2, exist_ok=True)
    rate, rahmen = 44100, 44100
    pcm = b"\x00\x01" * (2 * rahmen)
    heil = (b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt "
            + struct.pack("<IHHIIHH", 16, 1, 2, rate, rate * 4, 4, 16)
            + b"data" + struct.pack("<I", len(pcm)) + pcm)
    pfad = os.path.join(ordner2, "phrase.wav")
    with open(pfad, "wb") as f:
        f.write(heil)
    if j.wav_kurz(pfad) is None:
        print("  [ok]   Tonspur heil: keine Warnung")
    else:
        print("  [FEHL] Tonspur heil: Warnung trotz vollständiger Datei")
        befunde += 1
    with open(pfad, "wb") as f:
        f.write(heil[:len(heil) // 3])          # auf ein Drittel kürzen
    kurz = j.wav_kurz(pfad)
    if kurz:
        print("  [ok]   Tonspur abgeschnitten erkannt: %d von %d Bytes" % kurz)
    else:
        print("  [FEHL] Tonspur abgeschnitten: NICHT erkannt")
        befunde += 1
    warnungen = j.pedal_uebersieht(karte2)
    if warnungen:
        print("  [ok]   Liste warnt: %s" % warnungen[0][1][:60])
    else:
        print("  [FEHL] Liste warnt nicht vor der abgeschnittenen Tonspur")
        befunde += 1

    print("  Ergebnis: %s" % ("alles in Ordnung" if not befunde else "%d Befund(e)" % befunde))
    return 0 if not befunde else 1


if __name__ == "__main__":
    sys.exit(main())
