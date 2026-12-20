"""Tests für den Selbstaktualisierungs-Weg `_aktualisieren` (20.12.2026).

Anlaß: Die Coverage-Messung vom 20.12.2026 zeigte 143 von 144 Anweisungen
in `_aktualisieren` als nie ausgeführt. Hier wird der Weg mit einem
künstlichen ZIP ganz ohne Netz durchgespielt: Erfolg, Sicherung, und die
wichtigsten Fehlerfälle.

Aufruf: python3 -m pytest tests/test_aktualisieren_2026_12_20.py -q
"""
from __future__ import annotations

import importlib.util
import io
import sys
import zipfile
from pathlib import Path

import pytest

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location(
        "jamman_aktualisieren_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_aktualisieren_test"] = modul
    spec.loader.exec_module(modul)
    modul.sprache_setzen("de")
    return modul


class _Antwort(io.BytesIO):
    """Was `_url_oeffnen` liefert — als Kontextverwalter verwendbar."""

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def paket(dateien):
    roh = io.BytesIO()
    with zipfile.ZipFile(roh, "w") as z:
        for name, inhalt in dateien.items():
            z.writestr(name, inhalt)
    return roh.getvalue()


def stand_fuer(roh, **extra):
    stand = {"tag": "3.145.229", "url": "https://example.invalid/neu.zip",
             "groesse": len(roh), "zertifikat": True}
    stand.update(extra)
    return stand


def umgebung(tmp_path, monkeypatch, roh, stand, aktuell="3.145.228"):
    j = lade_werkzeug()
    ziel = tmp_path / "ziel"
    (ziel / ".jamman").mkdir(parents=True)
    (ziel / ".jamman" / "jamman.py").write_text(
        'FASSUNG = "3.145.228 (alt)"\n')
    (ziel / "README.txt").write_text("alt")
    monkeypatch.setattr(j, "__file__", str(ziel / ".jamman" / "jamman.py"))
    monkeypatch.setattr(j, "eigene_fassung", lambda: aktuell)
    monkeypatch.setattr(j, "neueste_fassung", lambda *a, **k: stand)
    monkeypatch.setattr(j, "einstellung_lesen", lambda *a, **k: "")
    monkeypatch.setattr(
        j, "_url_oeffnen",
        lambda anfrage, zeit, unsicher=False: _Antwort(roh))
    return j, ziel


def test_ersetzt_das_paket_und_legt_sicherung_an(tmp_path, monkeypatch):
    roh = paket({
        "jamman-card-tool/.jamman/jamman.py":
            'FASSUNG = "3.145.229 (neu)"\nprint("neu")\n',
        "jamman-card-tool/README.txt": "neu",
        "jamman-card-tool/NEU.txt": "x",
    })
    j, ziel = umgebung(tmp_path, monkeypatch, roh, stand_fuer(roh))

    erfolg, text = j._aktualisieren()

    assert erfolg is True, text
    assert "3.145.229" in text
    assert 'FASSUNG = "3.145.229' in (
        ziel / ".jamman" / "jamman.py").read_text()
    assert (ziel / "README.txt").read_text() == "neu"
    assert (ziel / "NEU.txt").read_text() == "x"
    sicherung = ziel / "sicherung-vor-update"
    assert 'FASSUNG = "3.145.228' in (
        sicherung / ".jamman" / "jamman.py").read_text()
    assert (sicherung / "README.txt").read_text() == "alt"


def test_bereits_neueste_meldet_ohne_zu_laden(tmp_path, monkeypatch):
    roh = paket({"jamman-card-tool/.jamman/jamman.py": 'FASSUNG = "3.145.229"\n'})
    j, ziel = umgebung(tmp_path, monkeypatch, roh,
                       stand_fuer(roh, tag="3.145.229"),
                       aktuell="3.145.229")
    monkeypatch.setattr(
        j, "_url_oeffnen",
        lambda *a, **k: (_ for _ in ()).throw(AssertionError("doch geladen")))

    erfolg, text = j._aktualisieren()

    assert erfolg is False
    assert "bereits die neueste Fassung" in text


def test_unvollstaendige_datei_wird_abgelehnt(tmp_path, monkeypatch):
    roh = paket({"jamman-card-tool/.jamman/jamman.py":
                 'FASSUNG = "3.145.229"\n'})
    j, ziel = umgebung(tmp_path, monkeypatch, roh,
                       stand_fuer(roh, groesse=len(roh) + 1))

    erfolg, text = j._aktualisieren()

    assert erfolg is False
    assert "unvollständig" in text
    assert 'FASSUNG = "3.145.228' in (
        ziel / ".jamman" / "jamman.py").read_text()


def test_kaputtes_zip_wird_abgelehnt(tmp_path, monkeypatch):
    roh = b"das ist kein zip"
    j, ziel = umgebung(tmp_path, monkeypatch, roh, stand_fuer(roh))

    erfolg, text = j._aktualisieren()

    assert erfolg is False
    assert "kein gültiges ZIP" in text


def test_fremde_fassung_im_zip_wird_abgelehnt(tmp_path, monkeypatch):
    roh = paket({"jamman-card-tool/.jamman/jamman.py":
                 'FASSUNG = "1.2.3 (fremd)"\n'})
    j, ziel = umgebung(tmp_path, monkeypatch, roh, stand_fuer(roh))

    erfolg, text = j._aktualisieren()

    assert erfolg is False
    assert "gehört nicht zur Fassung" in text


def test_fehlende_programmdatei_wird_erklaert(tmp_path, monkeypatch):
    roh = paket({"jamman-card-tool/README.txt": "nur text"})
    j, ziel = umgebung(tmp_path, monkeypatch, roh, stand_fuer(roh))

    erfolg, text = j._aktualisieren()

    assert erfolg is False
    assert "anderen Ordneraufteilung" in text


def test_ohne_url_gibt_es_einen_hinweis(tmp_path, monkeypatch):
    roh = paket({"jamman-card-tool/.jamman/jamman.py":
                 'FASSUNG = "3.145.229"\n'})
    j, ziel = umgebung(tmp_path, monkeypatch, roh, stand_fuer(roh, url=""))

    erfolg, text = j._aktualisieren()

    assert erfolg is False
    assert "keine Datei zum Herunterladen" in text


def test_im_app_buendel_wird_delegiert(tmp_path, monkeypatch):
    roh = paket({"jamman-card-tool/.jamman/jamman.py":
                 'FASSUNG = "3.145.229"\n'})
    j, ziel = umgebung(tmp_path, monkeypatch, roh, stand_fuer(roh))
    app_pfad = (tmp_path / "JamMan Card Tool.app" / "Contents" / "Resources"
                / "programm" / ".jamman" / "jamman.py")
    monkeypatch.setattr(j, "__file__", str(app_pfad))
    gerufen = []
    monkeypatch.setattr(j, "_bundle_aktualisieren",
                        lambda stand, sag: (gerufen.append(stand["tag"]), "ok")[1])

    ergebnis = j._aktualisieren()

    assert ergebnis == "ok"
    assert gerufen == ["3.145.229"]
