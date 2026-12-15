"""Einzeltests für die reinen Helfer des JamMan-Werkzeugs (pytest).

Anlaß 3.12.2026: Die Prüfskripte fahren das ganze Werkzeug — sie finden Fehler beim Ausführen,
aber nicht die stille Änderung eines Helfers. Diese Tests prüfen einzelne Funktionen in
Sekunden, ohne Karte, ohne Pedal, ohne Fenster.

Aufruf:  python -m pytest tests/test_kern.py -q
"""
from __future__ import annotations

import importlib.util
import os
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
QUELLE = WURZEL / ".jamman" / "jamman.py"


def lade_werkzeug():
    """Lädt jamman.py als Modul, ohne das Paket zu installieren."""
    spec = importlib.util.spec_from_file_location("jamman", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman"] = modul
    spec.loader.exec_module(modul)
    return modul


j = lade_werkzeug()
# Sprache festlegen: Ohne LANG in der Umgebung wählt das Werkzeug Englisch, und dann
# stimmen Texte wie »Verknüpfung zeigt auf« nicht. Der Test soll die Regel prüfen,
# nicht die Umgebung.
j.sprache_setzen("de")


class TestFassung:
    def test_fassung_ist_drei_teilig(self):
        assert re.fullmatch(r"\d+\.\d+\.\d+", j.eigene_fassung()), j.FASSUNG

    def test_fassung_traegt_ein_datum(self):
        assert re.search(r"\(\d{2}\.\d{2}\.\d{4}\)", j.FASSUNG), j.FASSUNG


class TestWerkzeugPfad:
    def test_bekanntes_programm_wird_gefunden(self):
        weg = j.werkzeug_pfad("sh")
        assert weg and os.path.exists(weg)

    def test_unbekanntes_programm_gibt_none(self):
        assert j.werkzeug_pfad("gibtsbestimmtnicht_4711") is None


class TestZielAufloesen:
    def test_ordner_bleibt_ordner(self, tmp_path):
        ziel, hinweis = j.ziel_aufloesen(str(tmp_path))
        assert Path(ziel) == tmp_path
        assert hinweis == ""

    def test_symbolischer_link_wird_aufgeloest(self, tmp_path):
        echt = tmp_path / "echt"
        echt.mkdir()
        link = tmp_path / "verknuepfung"
        os.symlink(echt, link)
        ziel, hinweis = j.ziel_aufloesen(str(link))
        assert Path(ziel) == echt
        assert "Verknüpfung" in hinweis

    def test_datei_bleibt_datei(self, tmp_path):
        datei = tmp_path / "datei.txt"
        datei.write_text("x", encoding="utf-8")
        ziel, hinweis = j.ziel_aufloesen(str(datei))
        assert Path(ziel) == datei
        assert hinweis == ""

    def test_fehlender_pfad_bleibt_wie_er_ist(self, tmp_path):
        fehlt = tmp_path / "gibtsnicht"
        ziel, hinweis = j.ziel_aufloesen(str(fehlt))
        assert Path(ziel) == fehlt
        assert hinweis == ""


class TestUebersetzung:
    def test_unbekannter_text_gibt_sich_selbst_zurueck(self):
        assert j.T("Ein Satz, den es im Katalog nicht gibt 4711") == \
            "Ein Satz, den es im Katalog nicht gibt 4711"

    def test_bekannter_text_wird_uebersetzt(self):
        """»Neu« steht im Katalog; irgendeine Sprache muß einen Wert liefern."""
        assert isinstance(j.T("Neu"), str) and j.T("Neu")


# --- Dateisystem-Erkennung (6.12.2026, Issue #5) -------------------------------
# Anlaß: Eine IM PEDAL formatierte Karte wurde für falsch erklärt, weil Linux FAT32
# »msdos« nennt und die Prüfung nur nach »fat« suchte.

def test_msdos_ist_fat():
    for name in ("msdos", "vfat", "msdosfs", "FAT32", "fat"):
        assert j.ist_fat(name), name


def test_exfat_ist_nicht_fat():
    for name in ("exfat", "EXFAT"):
        assert not j.ist_fat(name), name


def test_andere_dateisysteme_sind_nicht_fat():
    for name in ("ntfs", "ext4", "apfs", "hfs"):
        assert not j.ist_fat(name), name


# --- Startsicherung (6.12.2026) ------------------------------------------------
# Anlaß: Ein Prüflauf sicherte die Demo-Karte in den ECHTEN Sicherungsordner und
# löschte dort die älteste Sicherung. Karten unter dem Temp-Verzeichnis dürfen nie
# gesichert werden.

def test_pruef_karte_unter_temp_wird_nicht_gesichert(tmp_path, monkeypatch):
    karte = tmp_path / "JamManSoloXT" / "Patch01" / "PhraseA"
    karte.mkdir(parents=True)
    (karte.parent / "patch.xml").write_text("<x/>", encoding="utf-8")
    (karte / "phrase.xml").write_text("<Phrase><IsLoop>1</IsLoop></Phrase>",
                                      encoding="utf-8")
    assert j.karte_pruefen(str(tmp_path / "JamManSoloXT"))
    ziel = tmp_path / "Sicherungen"
    ziel.mkdir()
    monkeypatch.setattr(j, "SICHERUNG_WURZEL", str(ziel))
    j.beim_start_sichern(str(tmp_path / "JamManSoloXT"))
    assert list(ziel.iterdir()) == []


# --- Schreiben mit Größenprüfung (8.12.2026) -----------------------------------
# Anlaß: ARCHITEKTUR.md versprach für den USB-Weg »nach jeder Datei wird die
# Größe verglichen« — für Firmware stimmte das, für Patches und Audiodateien
# nicht. Ein halb übertragenes WAV ist am Pedal ein toter Platz.

class GeraetAttrappe:
    """Nimmt Schreibvorgänge an wie das Pedal; die gemeldete Größe ist einstellbar."""

    def __init__(self, wahrheit=None):
        self.dateien = {}
        self.geschrieben = []
        self.wahrheit = wahrheit

    def erstelle_ordner(self, pfad):
        self.dateien.setdefault(pfad, None)

    def schreibe_datei(self, pfad, daten, stopp=None, fortschritt=None):
        self.geschrieben.append(pfad)
        if fortschritt is not None:
            fortschritt(len(daten), len(daten))
        self.dateien[pfad] = daten

    def info(self, pfad, ist_ordner=False):
        groesse = len(self.dateien[pfad])
        if self.wahrheit is not None:
            groesse = self.wahrheit(groesse)
        return {"groesse": groesse}


def test_schreiben_mit_richtiger_groesse_geht_durch():
    g = GeraetAttrappe()
    daten = b"RIFF" + b"\0" * 100
    assert j._schreibe_und_pruefe(g, "/Patch01/PhraseA/phrase.wav", daten)
    assert g.dateien["/Patch01/PhraseA/phrase.wav"] == daten


def test_zu_kurze_datei_wird_gemeldet():
    import pytest
    g = GeraetAttrappe(wahrheit=lambda n: n - 1)
    with pytest.raises(RuntimeError) as fehler:
        j._schreibe_und_pruefe(g, "/Patch01/PhraseA/phrase.wav", b"x" * 50)
    assert "Nicht vollständig" in str(fehler.value)


def test_ohne_groessenmeldung_kein_abbruch():
    """Meldet das Pedal keine Größe (-1), wird nicht abgebrochen — blinder Fleck."""
    g = GeraetAttrappe(wahrheit=lambda n: -1)
    assert j._schreibe_und_pruefe(g, "/Patch01/patch.xml", b"<x/>")


def test_patch_schreiben_prueft_jede_datei(tmp_path):
    quelle = tmp_path / "Patch07"
    (quelle / "PhraseA").mkdir(parents=True)
    (quelle / "patch.xml").write_bytes(b"<patch/>")
    (quelle / "PhraseA" / "phrase.xml").write_bytes(b"<phrase/>")
    (quelle / "PhraseA" / "phrase.wav").write_bytes(b"RIFF" + b"\0" * 1000)
    g = GeraetAttrappe()
    j._patch_schreiben(g, str(quelle), "/JamManSoloXT/Patch07")
    assert len(g.geschrieben) == 3
    assert "/JamManSoloXT/Patch07/PhraseA/phrase.wav" in g.geschrieben


def test_patch_schreiben_bricht_bei_zu_kurzer_datei_ab(tmp_path):
    import pytest
    quelle = tmp_path / "Patch08"
    quelle.mkdir()
    (quelle / "patch.xml").write_bytes(b"<patch/>")
    g = GeraetAttrappe(wahrheit=lambda n: n - 1)
    with pytest.raises(RuntimeError):
        j._patch_schreiben(g, str(quelle), "/JamManSoloXT/Patch08")


# --- Pedal am USB-Anschluß (8.12.2026) ----------------------------------------
# Anlaß: »Datei aufs Pedal« soll ohne Kartenlaufwerk denselben Weg über USB
# nehmen; dafür muß die Frage »antwortet ein Pedal?« verläßlich beantwortet
# werden — und ohne Modul darf sie nicht abstürzen.

def test_pedal_ohne_modul_meldet_false(monkeypatch):
    def kaputt():
        raise RuntimeError("greenglass fehlt")
    monkeypatch.setattr(j, "_greenglass", kaputt)
    assert j.pedal_ueber_usb_da() is False


def test_pedal_mit_anschluss_meldet_true(monkeypatch):
    class Modul:
        @staticmethod
        def finde_anschluesse():
            return ["/dev/cu.usbmodem12201"]

    monkeypatch.setattr(j, "_greenglass", lambda: Modul)
    assert j.pedal_ueber_usb_da() is True


def test_pedal_ohne_anschluss_meldet_false(monkeypatch):
    class Modul:
        @staticmethod
        def finde_anschluesse():
            return []

    monkeypatch.setattr(j, "_greenglass", lambda: Modul)
    assert j.pedal_ueber_usb_da() is False


# --- Wiedergabe direkt im USB-Fenster ändern (15.12.2026) -------------------

def test_wiedergabe_setzen_aendert_nur_isloop():
    xml = (b'<?xml version="1.0"?><JamManPhrase><IsLoop>1</IsLoop>'
           b'<IsReversed>1</IsReversed><ID>probe</ID></JamManPhrase>')
    neu = j._wiedergabe_setzen(xml, "single")
    assert b"<IsLoop>0</IsLoop>" in neu
    assert b"<IsReversed>1</IsReversed>" in neu
    assert b"<ID>probe</ID>" in neu
    assert b"<IsLoop>1</IsLoop>" not in neu


def test_wiedergabe_setzen_nachtraeglich_einfuegen():
    xml = b'<JamManPhrase><IsReversed>1</IsReversed></JamManPhrase>'
    neu = j._wiedergabe_setzen(xml, "loop")
    assert b"<IsLoop>1</IsLoop>" in neu
    assert b"<IsReversed>1</IsReversed>" in neu


def test_wiedergabe_setzen_lehnt_unbekannten_wert_ab():
    import pytest
    with pytest.raises(ValueError):
        j._wiedergabe_setzen(b"<JamManPhrase><IsLoop>1</IsLoop></JamManPhrase>",
                             "vielleicht")
