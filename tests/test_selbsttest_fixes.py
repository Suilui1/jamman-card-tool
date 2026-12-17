"""Die Selbsttest-Fehler vom 13.12.2026 (pytest).

Anlaß: Der Windows-Selbsttest stand still (die Warteschleife fragte für immer
weiter), legte die Testkarte zweimal an und meldete Umgebungsgrenzen als Befund.
Diese Tests prüfen die reinen Helfer — ohne Karte, ohne Pedal, ohne Fenster.

Aufruf:  python -m pytest tests/test_selbsttest_fixes.py -q
"""
from __future__ import annotations

import importlib.util
import os
import pathlib
import sys


QUELLE = pathlib.Path(__file__).resolve().parents[1] / ".jamman" / "jamman.py"


def lade():
    spec = importlib.util.spec_from_file_location("jamman_selbsttest", QUELLE)
    modul = importlib.util.module_from_spec(spec)
    sys.modules["jamman_selbsttest"] = modul
    spec.loader.exec_module(modul)
    return modul


def test_testkarte_nur_einmal():
    """Der Block »Testkarte anlegen« stand doppelt; die alte 0,14-s-Karte gewann."""
    quelle = QUELLE.read_text(encoding="utf-8")
    assert quelle.count("    # 1. Testkarte anlegen") == 1
    assert "range(6000)" not in quelle


def test_untrusted_mount():
    j = lade()

    class Fehler(OSError):
        winerror = 448

    assert j._untrusted_mount(Fehler("x")) is True
    assert j._untrusted_mount(OSError("x")) is False


def test_ausfuehren_zeitueberschreitung():
    """Eine Zeitüberschreitung darf die Warteschleife nicht mehr endlos machen."""
    j = lade()
    text = j._selbsttest_ausfuehren(
        [sys.executable, "-c", "import time; time.sleep(3)"],
        dict(os.environ), grenze=1)
    assert "nicht geantwortet" in text


def test_ausfuehren_startfehler():
    j = lade()
    text = j._selbsttest_ausfuehren(["gibt-es-nicht-xyz"], dict(os.environ))
    assert "konnte nicht ausgeführt werden" in text


def test_werkzeug_pfad_winget_ueber_profil(monkeypatch, tmp_path):
    """ffmpeg wird auch gefunden, wenn LOCALAPPDATA/PATH fehlen (13.12.2026)."""
    j = lade()
    monkeypatch.setattr(j, "WINDOWS", True)
    monkeypatch.setattr(j.shutil, "which", lambda name: None)
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.delenv("LOCALAPPDATA", raising=False)
    ziel = tmp_path / "AppData" / "Local" / "Microsoft" / "WinGet" / "Links"
    ziel.mkdir(parents=True)
    ffmpeg = ziel / "ffmpeg.exe"
    ffmpeg.write_bytes(b"")
    assert j.werkzeug_pfad("ffmpeg") == str(ffmpeg)


def test_rechtsklick_oeffnet_kein_natives_menue():
    """Der Rechtsklick-Schritt darf kein tk_popup-Menü öffnen (13.12.2026)."""
    quelle = QUELLE.read_text(encoding="utf-8")
    abschnitt = quelle.split("def rechtsklick():", 1)[1].split('schritt("Rechtsklick"', 1)[0]
    assert "event_generate(folge" not in abschnitt
    assert "w.bind(folge)" in abschnitt


def test_rund_klassen_nehmen_fehlendes_configure_ereignis_an():
    """Tk/xvfb rief den <Configure>-Rückruf beim Teilen-Fenster ohne Event."""
    quelle = QUELLE.read_text(encoding="utf-8")
    assert quelle.count('bind("<Configure>", lambda e: self._plane_zeichnen())') == 0
    assert quelle.count('bind("<Configure>", lambda e=None: self._plane_zeichnen())') >= 3


def test_neustart_pfade_im_bundle(monkeypatch, tmp_path):
    """Im Bündel müssen die Marken im Programmordner liegen (13.12.2026)."""
    j = lade()
    app = tmp_path / "Test.app"
    prog = app / "Contents" / "Resources" / "programm"
    prog.mkdir(parents=True)
    macos = app / "Contents" / "MacOS"
    macos.mkdir()
    monkeypatch.setattr(j.sys, "argv", [str(macos / "JamMan Card Tool")])
    anf, err = j._neustart_pfade()
    assert anf == str(prog / "neustart-angefordert.txt")
    assert err == str(prog / "neustart-erreicht.txt")


def test_neustart_pfade_aus_jamman_ordner(monkeypatch, tmp_path):
    """jamman.py liegt in .jamman — die Marken gehören eine Ebene höher."""
    j = lade()
    prog = tmp_path / "programm"
    (prog / ".jamman").mkdir(parents=True)
    monkeypatch.setattr(j.sys, "argv", [str(prog / ".jamman" / "jamman.py")])
    anf, err = j._neustart_pfade()
    assert anf == str(prog / "neustart-angefordert.txt")
    assert err == str(prog / "neustart-erreicht.txt")


def test_neustart_umgeht_die_sperre(monkeypatch):
    """Die neue Instanz darf nicht an der Sperre der alten scheitern."""
    j = lade()
    monkeypatch.setattr(j, "_NEUSTART_BYPASS", True)
    assert j._instanz_sperre() is True




def test_kartenordner_jamman_solo():
    """JamMan Solo (Issue #8): Ordner 'xml' wird erkannt und beschrieben."""
    j = lade()
    assert "xml" in j.KARTENORDNER
    assert j.UNTERORDNER == "xml"
    assert not j.nur_lesen("xml")
    assert not j.nur_lesen("JamManSoloXT")


def test_solo_zielformat_ist_mono():
    j = lade()
    assert j.zielformat("xml") == (44100, 16, 1)
    assert j.zielformat("JamManSoloXT") == (44100, 16, 2)
    assert j.zielformat("JamManStereo") == (44100, 16, 2)


def _erzwinge_rueckfall(j, monkeypatch):
    """Der reine Python-Weg muß wirklich laufen (ohne afconvert/ffmpeg)."""
    monkeypatch.setattr(j, "MAC", False)
    monkeypatch.setattr(j, "werkzeug_pfad", lambda name: None)


def test_wandle_nach_mono(tmp_path, monkeypatch):
    """Aus einem Stereo-WAV wird für den Solo ein Mono-WAV — über den Rückfallweg."""
    import struct
    import wave
    j = lade()
    _erzwinge_rueckfall(j, monkeypatch)
    quelle = tmp_path / "stereo.wav"
    with wave.open(str(quelle), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes(struct.pack("<hh", 12000, -12000) * 200)
    ziel = tmp_path / "mono.wav"
    assert j.wandle_nach_44k(str(quelle), str(ziel), 1)
    _dauer, rate, kanaele, bits = j.wav_info(str(ziel))
    assert (rate, kanaele, bits) == (44100, 1, 16)
    with wave.open(str(ziel), "rb") as w:
        assert w.readframes(w.getnframes()) == struct.pack("<h", 0) * 200


def test_wandle_nach_stereo_und_mehrkanal(tmp_path, monkeypatch):
    """Mono -> Stereo verdoppelt; mehr als 2 Kanäle werden gemittelt."""
    import struct
    import wave
    j = lade()
    _erzwinge_rueckfall(j, monkeypatch)

    mono = tmp_path / "mono.wav"
    with wave.open(str(mono), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes(struct.pack("<h", 1234) * 200)
    stereo = tmp_path / "stereo.wav"
    assert j.wandle_nach_44k(str(mono), str(stereo), 2)
    with wave.open(str(stereo), "rb") as w:
        assert w.getnchannels() == 2
        assert w.readframes(w.getnframes()) == struct.pack("<hh", 1234, 1234) * 200

    vier = tmp_path / "vier.wav"
    with wave.open(str(vier), "wb") as w:
        w.setnchannels(4); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes(struct.pack("<hhhh", 1000, 2000, 3000, 4000) * 100)
    eins = tmp_path / "eins.wav"
    assert j.wandle_nach_44k(str(vier), str(eins), 1)
    with wave.open(str(eins), "rb") as w:
        assert w.getnchannels() == 1
        assert w.readframes(w.getnframes()) == struct.pack("<h", 2500) * 100
