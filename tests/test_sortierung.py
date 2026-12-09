"""Sortierung »Name«: nach dem Patch-Namen, leere Namen ans Ende.

Anlaß (9.12.2026, Julius): »aber wenn ich name wähle ändert sich nichts« — sortiert
wurde nach dem ORDNERnamen (Patch01, Patch02 …), also genau wie »Ordner«.
"""
import importlib.util
import pathlib
import sys

QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade():
    name = "jamman_sortierung"
    if name in sys.modules:
        return sys.modules[name]
    spez = importlib.util.spec_from_file_location(name, QUELLE)
    modul = importlib.util.module_from_spec(spez)
    sys.modules[name] = modul
    spez.loader.exec_module(modul)
    return modul


def test_sortiert_nach_patch_namen():
    j = lade()
    zeilen = [{"name": "Patch01", "pname": "Zebra"},
              {"name": "Patch02", "pname": "Amsel"},
              {"name": "Patch03", "pname": "Monosee"}]
    zeilen.sort(key=j.sortierschluessel_name)
    assert [z["pname"] for z in zeilen] == ["Amsel", "Monosee", "Zebra"]


def test_leere_namen_ans_ende():
    j = lade()
    zeilen = [{"pname": ""}, {"pname": "Bass"}, {"pname": "   "}, {"pname": "Aal"}]
    zeilen.sort(key=j.sortierschluessel_name)
    assert [z["pname"].strip() for z in zeilen] == ["Aal", "Bass", "", ""]


def test_gross_klein_egal():
    j = lade()
    zeilen = [{"pname": "zeta"}, {"pname": "Alpha"}]
    zeilen.sort(key=j.sortierschluessel_name)
    assert [z["pname"] for z in zeilen] == ["Alpha", "zeta"]


def test_nicht_nach_ordnernamen():
    j = lade()
    zeilen = [{"name": "Patch01", "pname": "Zebra"},
              {"name": "Patch02", "pname": "Amsel"}]
    zeilen.sort(key=j.sortierschluessel_name)
    assert [z["name"] for z in zeilen] == ["Patch02", "Patch01"]
