"""Tests für die Sicherung auf die externe Platte (Auftrag A, 13.12.2026).

Anlaß: Julius: »nach dem holen auf die externe platte sichern« — über den Finder,
weil macOS dem Werkzeug das Schreiben dort verweigern darf. Diese Tests prüfen die
Bausteine einzeln, in Sekunden, ohne Karte, ohne Pedal, ohne Fenster.

Aufruf:  python -m pytest tests/test_sicherung_platte.py -q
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
    spec = importlib.util.spec_from_file_location("jamman", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman"] = modul
    spec.loader.exec_module(modul)
    return modul


j = lade_werkzeug()
j.sprache_setzen("de")


def quelle_bauen(wurzel: Path) -> Path:
    """Eine kleine »geholte Kopie« mit einem Patch und einer Aufnahme."""
    kopie = wurzel / "JamManSoloXT"
    (kopie / "Patch01").mkdir(parents=True)
    (kopie / "Patch01" / "patch.xml").write_text("<patch/>", encoding="utf-8")
    (kopie / "Patch01" / "loop.wav").write_bytes(b"RIFF")
    return kopie


class TestName:
    def test_name_traegt_datum_und_geraet(self):
        name = j.sicherung_name("JamManSoloXT")
        assert name.startswith("JamManSoloXT-")
        # Datum im Namen, damit die Ordnung nach Namen die zeitliche ist.
        assert re.search(r"-\d{4}-\d{2}-\d{2}-\d{6}$", name), name


class TestBegrenzen:
    def test_behaelt_die_letzten_fuenf(self, tmp_path):
        for i in range(7):
            (tmp_path / ("JamManSoloXT-2026-12-13-%04d" % i)).mkdir()
        weg = j._sicherungen_begrenzen(str(tmp_path), 5)
        assert weg == 2
        uebrig = sorted(p.name for p in tmp_path.iterdir())
        assert len(uebrig) == 5
        assert uebrig[0].endswith("-0002"), uebrig
        assert not (tmp_path / "JamManSoloXT-2026-12-13-0000").exists()

    def test_weniger_als_fuenf_bleiben(self, tmp_path):
        for i in range(3):
            (tmp_path / ("JamManSoloXT-2026-12-13-%04d" % i)).mkdir()
        assert j._sicherungen_begrenzen(str(tmp_path), 5) == 0
        assert len(list(tmp_path.iterdir())) == 3


class TestSicherungEigenerWeg:
    def test_kopie_landet_unter_intern_mit_datum(self, tmp_path):
        kopie = quelle_bauen(tmp_path)
        ziel = tmp_path / "platte"
        ziel.mkdir()
        ok, text = j.sicherung_auf_platte(str(kopie), "JamManSoloXT", str(ziel))
        assert ok, text
        intern = ziel / "intern"
        eintraege = sorted(p.name for p in intern.iterdir())
        assert len(eintraege) == 1
        assert eintraege[0].startswith("JamManSoloXT-")
        sicherung = intern / eintraege[0]
        assert (sicherung / "Patch01" / "loop.wav").read_bytes() == b"RIFF"
        # Die QUELLE bleibt stehen — kopiert, nicht verschoben.
        assert (kopie / "Patch01" / "loop.wav").exists()

    def test_zweite_sicherung_verdraengt_die_erste_nicht(self, tmp_path):
        kopie = quelle_bauen(tmp_path)
        ziel = tmp_path / "platte"
        ziel.mkdir()
        assert j.sicherung_auf_platte(str(kopie), "A", str(ziel))[0]
        assert j.sicherung_auf_platte(str(kopie), "B", str(ziel))[0]
        assert len(list((ziel / "intern").iterdir())) == 2

    def test_fehlendes_ziel_meckert_und_schreibt_nichts(self, tmp_path):
        kopie = quelle_bauen(tmp_path)
        ok, text = j.sicherung_auf_platte(str(kopie), "JamManSoloXT",
                                          str(tmp_path / "gibtsnicht"))
        assert not ok
        assert "Zielordner" in text


class TestFinderWeg:
    """Der Weg über den Finder — der eigentliche Grund für Auftrag A."""

    def test_finder_legt_intern_an_und_kopiert(self, tmp_path):
        if sys.platform != "darwin":
            return
        kopie = quelle_bauen(tmp_path)
        ziel = tmp_path / "platte"
        ziel.mkdir()
        ok, text = j._finder_kopie(str(kopie), str(ziel), "JamManSoloXT-2026-12-13-0001")
        assert ok, text
        sicherung = ziel / "intern" / "JamManSoloXT-2026-12-13-0001"
        assert (sicherung / "Patch01" / "patch.xml").exists(), text
