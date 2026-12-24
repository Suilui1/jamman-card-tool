"""Regression 24.12.2026 — auf Windows kein ffmpeg-Konsolenfenster beim Scrollen.

Julius: „auf win ploppt beim scrollen immer kurz ein ffmpeg terminal fenster auf“.
Ursache: ffmpeg/ffprobe werden per subprocess.run ohne CREATE_NO_WINDOW gestartet.
Auf Windows blitzt dann bei jedem Start ein schwarzes Fenster auf — besonders beim
Scrollen, wo nach 350 ms Ruhe neu gemischt wird.
"""
from __future__ import annotations

import ast
import importlib.util
import sys
import wave
from pathlib import Path

QUELLE = Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade_werkzeug():
    spec = importlib.util.spec_from_file_location(
        "jamman_ffmpeg_fenster_test", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_ffmpeg_fenster_test"] = modul
    spec.loader.exec_module(modul)
    return modul


def _ffmpeg_aufrufe():
    text = QUELLE.read_text(encoding="utf-8")
    baum = ast.parse(text)
    treffer = []
    for knoten in ast.walk(baum):
        if not (isinstance(knoten, ast.Call)
                and isinstance(knoten.func, ast.Attribute)
                and knoten.func.attr in ("run", "Popen")
                and isinstance(knoten.func.value, ast.Name)
                and knoten.func.value.id == "subprocess"):
            continue
        quelle = ast.get_source_segment(text, knoten) or ""
        if ("ffmpeg" in quelle or "ffprobe" in quelle
                or "[ff," in quelle.replace(" ", "")):
            treffer.append((knoten, quelle))
    return treffer


def test_alle_ffmpeg_aufrufe_haben_create_no_window():
    treffer = _ffmpeg_aufrufe()
    assert len(treffer) >= 5, "ffmpeg-Aufrufe nicht gefunden: %d" % len(treffer)
    fehlt = [k.lineno for k, _ in treffer
             if not any(x.arg == "creationflags" for x in k.keywords)]
    assert not fehlt, "ffmpeg/ffprobe ohne CREATE_NO_WINDOW: Zeilen %s" % fehlt


def _kleine_wav(pfad):
    with wave.open(str(pfad), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(b"\0" * 4 * 200)


def test_mische_ton_und_klick_gibt_creationflags_weiter(tmp_path, monkeypatch):
    j = lade_werkzeug()
    ton = tmp_path / "ton.wav"
    klick = tmp_path / "klick.wav"
    ziel = tmp_path / "mix.wav"
    _kleine_wav(ton)
    _kleine_wav(klick)

    monkeypatch.setattr(j, "werkzeug_pfad",
                        lambda name: "ffmpeg" if name == "ffmpeg" else None)
    gesehen = {}

    class _Ergebnis:
        returncode = 0

    def fake_run(befehl, **kwargs):
        gesehen["kw"] = kwargs
        Path(befehl[-1]).write_bytes(b"RIFF" + b"\0" * 100)
        return _Ergebnis()

    monkeypatch.setattr(j.subprocess, "run", fake_run)
    ergebnis = j.mische_ton_und_klick(str(ton), str(klick), str(ziel))
    assert ergebnis == str(ziel)
    assert gesehen.get("kw", {}).get("creationflags") == j.OHNE_FENSTER, (
        "mische_ton_und_klick startet ffmpeg ohne CREATE_NO_WINDOW")
