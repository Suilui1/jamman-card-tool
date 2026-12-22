"""Sprachkorrekturen 22.12.2026 (3.145.244).

Anlaß: Der Selbsttest kürzte die Fehlermeldung auf 120 Zeichen und schnitt
dabei den Satzschluß ab. Außerdem liefen mehrere Ausgaben des Selbsttests an
T() vorbei und blieben in allen nichtdeutschen Sprachen deutsch.
"""
from __future__ import annotations

import ast
import importlib.util
import pathlib
import sys

QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"
SPRACHEN = ("de", "en", "fr", "es", "it", "pt", "ja", "zh")
FEHLER = "Fehler: '%s' ist kein Ordner. Bitte den Ordner auswählen, in dem gesichert werden soll."
ENDE = {
    "de": "gesichert werden soll.",
    "en": "into.",
    "fr": "de sauvegarde.",
    "es": "la copia.",
    "it": "il backup.",
    "pt": "guardada.",
    "ja": "選んでください。",
    "zh": "文件夹。",
}


def lade():
    name = "jamman_selbsttest_uebersetzung_2026_12_22"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules[name] = modul
    spec.loader.exec_module(modul)
    return modul


def test_fehlertext_wird_in_acht_sprachen_nicht_gekuerzt():
    quelle = QUELLE.read_text(encoding="utf-8")
    assert "str(fehler)[:120]" not in quelle
    j = lade()
    pfad = "/Users/h.test/.jamman-test/" + "x" * 70 + "/ziel"
    try:
        for sprache in SPRACHEN:
            j.sprache_setzen(sprache)
            voll = j.T(FEHLER) % pfad
            assert len(voll) > 120, sprache
            assert voll.endswith(ENDE[sprache]), (sprache, voll[-50:])
    finally:
        j.sprache_setzen("de")


def test_audiotest_hat_in_acht_sprachen_keine_deutschen_rohzeilen():
    j = lade()
    deutsche_reste = ("Dauer lesen:", "Schneiden:", "Angleichen:", "Kürzen:",
                      "Ergebnis:", "MP3/FLAC: ffmpeg fehlt", "nicht prüfbar")
    try:
        for sprache in SPRACHEN:
            j.sprache_setzen(sprache)
            gut, bericht = j.audiotest(ausgeben=False)
            # gut hängt u. a. von einem optionalen ffmpeg im Testrechner ab.
            # Für diesen Texttest zählt der sprachliche Bericht, nicht das
            # Vorhandensein des Zusatzprogramms.
            assert isinstance(gut, bool), sprache
            if sprache != "de":
                for rest in deutsche_reste:
                    assert rest not in bericht, (sprache, rest)
    finally:
        j.sprache_setzen("de")


def test_kein_T_auf_vorformatierten_text():
    baum = ast.parse(QUELLE.read_text(encoding="utf-8"))
    falsch = []
    for knoten in ast.walk(baum):
        if not isinstance(knoten, ast.Call) or getattr(knoten.func, "id", "") != "T":
            continue
        if knoten.args and isinstance(knoten.args[0], ast.BinOp):
            falsch.append(knoten.lineno)
    assert not falsch, "T() erhält einen bereits formatierten Ausdruck: %s" % falsch


def test_rohe_ausgaben_mit_uebersetzung_sind_an_T_gebunden():
    quelle = QUELLE.read_text(encoding="utf-8")
    for stelle in (
        'T("Dauer lesen: %.3f s · %d Hz · %d Kanal/Kanäle · %d Bit %s")',
        'T("Schneiden: %.3f s, Inhalt %s %s")',
        'T("Angleichen: Spitze %.3f dBFS (Ziel -1,000) %s")',
        'T("Kürzen: %.3f s, Ende auf %d %s")',
        'T("Ergebnis: %s")',
        'T("Funktionstest des JamMan Card Tool")',
        'T("Testkarte: %s")',
        'T("%d Befund(e) — bitte mitschicken (stehen auch in %s).")',
    ):
        assert stelle in quelle, stelle


def test_alle_T_texte_haben_eintraege_in_allen_sieben_zielsprachen():
    import re

    j = lade()
    baum = ast.parse(QUELLE.read_text(encoding="utf-8"))
    schluessel = {
        re.sub(r"\s+", " ", n.args[0].value).strip()
        for n in ast.walk(baum)
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "T"
        and n.args and isinstance(n.args[0], ast.Constant)
        and isinstance(n.args[0].value, str) and n.args[0].value.strip()
    }
    for sprache in ("en", "fr", "es", "it", "pt", "ja", "zh"):
        katalog = {re.sub(r"\s+", " ", k).strip() for k in j.TEXTE[sprache]}
        fehlend = sorted(schluessel - katalog)
        assert not fehlend, (sprache, fehlend[:5])
