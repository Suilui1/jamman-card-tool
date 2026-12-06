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
