"""Regressionstests aus der verschärften Nachprüfung vom 22.12.2026.

Geprüft werden die zwei am selben Tag gefundenen Sicherungsfehler:
  1. Die Sicherungswurzel darf nach dem Einhängen der Platte wieder auf den
     Alias wechseln, ohne dass die App neu gestartet werden muss.
  2. Der Nachziehhelfer darf vorhandene Sicherungen im Ziel nicht löschen,
     sondern muss additiv zusammenführen.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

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


def test_sicherungswurzel_wird_nach_einbinden_neu_aufgeloest(tmp_path, monkeypatch):
    alt_wurzel = j.SICHERUNG_WURZEL
    alt_auto = j._SICHERUNG_WURZEL_AUTO
    alt_fallback = j.SICHERUNG_FALLBACK
    try:
        lokal = str(tmp_path / "JamMan-Sicherung-lokal")
        extern = str(tmp_path / "KrausemusiK" / "JamMan-Sicherung")
        j.SICHERUNG_WURZEL = lokal
        j._SICHERUNG_WURZEL_AUTO = lokal
        j.SICHERUNG_FALLBACK = True
        monkeypatch.setattr(j, "_sicherungswurzel", lambda pfad: extern)
        assert j._sicherungswurzel_aktuell() == extern
        assert j.SICHERUNG_WURZEL == extern
        assert j.SICHERUNG_FALLBACK is False
    finally:
        j.SICHERUNG_WURZEL = alt_wurzel
        j._SICHERUNG_WURZEL_AUTO = alt_auto
        j.SICHERUNG_FALLBACK = alt_fallback


def test_ausdruecklicher_testpfad_bleibt_stehen(tmp_path, monkeypatch):
    alt_wurzel = j.SICHERUNG_WURZEL
    alt_auto = j._SICHERUNG_WURZEL_AUTO
    try:
        testpfad = str(tmp_path / "Test-Sicherungen")
        j.SICHERUNG_WURZEL = testpfad
        j._SICHERUNG_WURZEL_AUTO = "/ein/anderer/automatischer/pfad"
        monkeypatch.setattr(j, "_sicherungswurzel", lambda pfad: "/sollte/nicht/kommen")
        assert j._sicherungswurzel_aktuell() == testpfad
    finally:
        j.SICHERUNG_WURZEL = alt_wurzel
        j._SICHERUNG_WURZEL_AUTO = alt_auto


def test_nachziehen_fuegt_additiv_zusammen(tmp_path):
    helper = WURZEL.parent / "werkzeuge" / "jamman_sicherung_nachziehen.py"
    if not helper.is_file():
        pytest.skip("lokaler Nachziehhelfer ist außerhalb des Repos")
    spec = importlib.util.spec_from_file_location("nachziehen_244", helper)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["nachziehen_244"] = modul
    spec.loader.exec_module(modul)
    quelle = tmp_path / "lokal"
    ziel = tmp_path / "ziel"
    (quelle / "Patch50" / "alt").mkdir(parents=True)
    (quelle / "Patch50" / "alt" / "a.txt").write_text("alt", encoding="utf-8")
    (ziel / "Patch50" / "neu").mkdir(parents=True)
    (ziel / "Patch50" / "neu" / "b.txt").write_text("neu", encoding="utf-8")
    (ziel / "Patch01").mkdir()
    (ziel / "Patch01" / "c.txt").write_text("bleibt", encoding="utf-8")
    modul._kopiere(quelle, ziel)
    assert (ziel / "Patch50" / "alt" / "a.txt").read_text(encoding="utf-8") == "alt"
    assert (ziel / "Patch50" / "neu" / "b.txt").read_text(encoding="utf-8") == "neu"
    assert (ziel / "Patch01" / "c.txt").read_text(encoding="utf-8") == "bleibt"
    assert modul._mindestens_alle_quelle_im_ziel(quelle, ziel)


def test_nachziehen_ueberschreibt_konflikt_nicht(tmp_path):
    helper = WURZEL.parent / "werkzeuge" / "jamman_sicherung_nachziehen.py"
    if not helper.is_file():
        pytest.skip("lokaler Nachziehhelfer ist außerhalb des Repos")
    spec = importlib.util.spec_from_file_location("nachziehen_244b", helper)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["nachziehen_244b"] = modul
    spec.loader.exec_module(modul)
    quelle = tmp_path / "lokal"
    ziel = tmp_path / "ziel"
    quelle.mkdir()
    ziel.mkdir()
    (quelle / "gleich.txt").write_text("lokal", encoding="utf-8")
    (ziel / "gleich.txt").write_text("anders", encoding="utf-8")
    try:
        modul._kopiere(quelle, ziel)
    except OSError as fehler:
        assert "anderem Inhalt" in str(fehler)
    else:
        raise AssertionError("Konflikt wurde nicht gemeldet")
    assert (ziel / "gleich.txt").read_text(encoding="utf-8") == "anders"
