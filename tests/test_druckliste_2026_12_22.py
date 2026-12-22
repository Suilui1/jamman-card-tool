"""Regressionstests zur Druckfunktion der Patchliste (3.145.247, 22.12.2026).

Julius: »ich will die patchliste drucken können« und »die sortierung muss
auswählbar sein«. Geprüft werden die reine Druck-Sortierung, die Seitenteilung
und die HTML-Fassung (mit Maskierung der Patch-Namen aus der XML-Datei).
"""
from __future__ import annotations

import importlib.util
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
SPRACHEN = ("en", "fr", "es", "it", "pt", "ja", "zh")


def zeile(nr, name, dauer):
    return {"nummer": nr, "pname": name, "name": "Patch%02d" % nr,
            "dauer": dauer, "dauertext": "0:%04.1f" % dauer,
            "stop": "fade", "wiedergabe": "single", "tempo": "120 BPM",
            "rhy": "ohne", "hat_ton": True}


def test_sortierung_platz_name_dauer():
    zs = [zeile(2, "Zebra", 30.0), zeile(1, "Alpha", 10.0), zeile(3, "Mitte", 99.0)]
    assert [z["nummer"] for z in j.druck_sortieren(zs, "ordner")] == [1, 2, 3]
    assert [z["pname"] for z in j.druck_sortieren(zs, "name")] == [
        "Alpha", "Mitte", "Zebra"]
    assert [z["nummer"] for z in j.druck_sortieren(zs, "dauer")] == [3, 2, 1]


def test_seiten_zu_je_zwoelf():
    zs = [zeile(n, "P%d" % n, 1.0) for n in range(1, 26)]
    seiten = j.druck_seiten(zs)
    assert [len(s) for s in seiten] == [12, 12, 1]
    assert [z["nummer"] for z in seiten[0]] == list(range(1, 13))
    assert [z["nummer"] for z in seiten[2]] == [25]
    assert j.druck_seiten([]) == []


def test_werte_und_fehlender_dauertext():
    z = zeile(1, "Alpha", 34.0)
    assert j.druck_werte(z) == ["1", "Alpha", "0:34.0", "fade",
                                "single", "120 BPM", "ohne"]
    z2 = {"nummer": 2, "pname": "Ohne Ton", "dauer": 0, "dauertext": "—"}
    assert j.druck_werte(z2)[2] == "—"


def test_html_hat_spalten_kopf_seite_und_summe():
    zs = [zeile(1, "Alpha", 34.0), zeile(2, "Beta", 59.9)]
    h = j.druck_html(zs, "dauer", "Speicherkarte des JamMan",
                     "/tmp/demo-karte", "22.12.2026", "3.145.247")
    for wert in ("Patchliste", "Platz", "Name", "Dauer", "Ende", "Wiedergabe",
                 "Tempo", "Rhythmus", "Seite 1 von 1", "Gedruckt am 22.12.2026",
                 "Gesamt:", "1:34 Minuten", "Alpha", "Beta"):
        assert wert in h, wert
    # dauer-Sortierung: Beta (59,9 s) steht vor Alpha (34,0 s)
    assert h.index("Beta") < h.index("Alpha")
    assert "window.print()" in h


def test_html_maskiert_namen_aus_der_xml():
    zs = [zeile(1, "<script>alert(1)</script>", 1.0)]
    h = j.druck_html(zs, "ordner", "Karte", "/tmp/x", "22.12.2026", "3.145.247")
    assert "<script>alert(1)</script>" not in h
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in h


def test_acht_sprachen_haben_drucktexte():
    for sprache in SPRACHEN:
        j.sprache_setzen(sprache)
        h = j.druck_html([zeile(1, "Alpha", 34.0)], "ordner", "Karte",
                         "/tmp/x", "22.12.2026", "3.145.247")
        assert j.T("Patchliste") in h
        assert j.T("Seite %d von %d") % (1, 1) in h
        assert j.T("Patchliste") != "Patchliste", sprache
        assert "window.print()" in h
    j.sprache_setzen("de")
