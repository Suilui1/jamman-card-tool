"""Regressionstests für die Sprach- und Dialogkorrekturen in 3.145.238.

Anlaß: Sprachstil-Sichtung 21.12.2026 (1046 LanguageTool-Hinweise) und die
Dialog-Sichtprüfung 19 × 8 Sprachen. Diese Tests halten die Kriterien fest.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"
SPRACHEN = ("de", "en", "fr", "es", "it", "pt", "ja", "zh")


def lade():
    spec = importlib.util.spec_from_file_location("jamman_textkorrekturen", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_textkorrekturen"] = modul
    spec.loader.exec_module(modul)
    return modul


def test_grammatik_selbst_update():
    m = lade()
    m.sprache_setzen("de")
    assert "den Selbst-Update" not in m.TEXTE["en"]
    assert any("das Selbst-Update" in k for k in m.TEXTE["en"])


def test_englische_anfuehrung_und_franzoesische_firmware():
    m = lade()
    assert "Everywhere says \u201cas template\u201d - nothing to apply." in m.TEXTE["en"].values()
    assert "la firmware" not in m.TEXTE["fr"].values()
    assert "Dossier cible du firmware" in m.TEXTE["fr"].values()
    assert "Appliquer le firmware" in m.TEXTE["fr"].values()


def test_franzoesische_auslassungspunkte_geschuetzt():
    m = lade()
    fr = list(m.TEXTE["fr"].values())
    assert any("\u00a0…" in v for v in fr)
    assert not any(" …" in v for v in fr)


def test_spanische_und_portugiesische_anfuehrungszeichen():
    m = lade()
    es = list(m.TEXTE["es"].values())
    assert not any("« " in v or " »" in v for v in es)
    assert not any("sólo" in v for v in es)
    pt = list(m.TEXTE["pt"].values())
    assert not any("„" in v for v in pt)
    assert not any("ficheiro" in v.lower() for v in pt)
    assert not any(" …" in v.lstrip() for v in pt)


def test_ffmpeg_anleitung_ist_uebersetzt():
    m = lade()
    try:
        for sprache in SPRACHEN:
            m.sprache_setzen(sprache)
            text = m.ffmpeg_anleitung()
            assert "ffmpeg" in text
            if sprache != "de":
                assert "brauchen ffmpeg" not in text
    finally:
        m.sprache_setzen("de")


def test_zuruecknehmen_heisst_nicht_wie_abbrechen():
    m = lade()
    try:
        for sprache in ("fr", "it"):
            m.sprache_setzen(sprache)
            assert m.T("Zurücknehmen") != m.T("Abbrechen")
    finally:
        m.sprache_setzen("de")


def test_dezimal_komma_nur_in_komma_sprachen():
    m = lade()
    try:
        m.sprache_setzen("de")
        assert m._komma("Die Datei ist 12.5 Minuten lang.") == "Die Datei ist 12,5 Minuten lang."
        m.sprache_setzen("en")
        assert m._komma("File is 12.5 minutes long.") == "File is 12.5 minutes long."
        m.sprache_setzen("fr")
        assert m._komma("12.5 minutes") == "12,5 minutes"
    finally:
        m.sprache_setzen("de")
