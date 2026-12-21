"""Die Instanzsperre darf den eigenen Neuaufbau nicht aussperren.

Anlaß 12.12.2026 (Julius: »meldung beim sprachwechsel, dann crash, kein fenster«):
Beim Sprachwechsel baut das Fenster sich neu, indem es `gui()` ein zweites Mal
aufruft. Auf dem Mac verweigert `flock` demselben Prozeß den zweiten Griff auf
eine neue Dateikennung — die Meldung »läuft bereits« erschien und das Fenster
blieb weg.
"""
import importlib.util
import pathlib

QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade():
    spec = importlib.util.spec_from_file_location("jamman_sperre", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def test_zweiter_griff_im_eigenen_prozess(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    modul = lade()
    assert modul._instanz_sperre() is True
    # Sprachwechsel: derselbe Prozeß baut das Fenster neu.
    assert modul._instanz_sperre() is True


def test_fenstertest_umgeht_die_sperre(monkeypatch):
    """Der „Selbsttest …“-Knopf im laufenden Fenster startet einen Kindprozeß.

    Dieser darf für sein Testfenster nicht an der Ein-Instanz-Sperre des
    Hauptfensters scheitern (21.12.2026: der Fensterteil wurde nie geprüft).
    """
    modul = lade()
    monkeypatch.setattr(modul, "_FENSTERTEST_OHNE_SPERRE", True)
    assert modul._instanz_sperre() is True
