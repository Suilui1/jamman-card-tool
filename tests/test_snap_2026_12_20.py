"""Die Snap-Version muss automatisch mit der App-Fassung mitgehen."""
from __future__ import annotations

import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]


def test_snap_rezept_hat_die_fassung_der_app():
    programm = (WURZEL / ".jamman" / "jamman.py").read_text(encoding="utf-8")
    fassung = re.search(r'FASSUNG\s*=\s*"([0-9.]+)', programm).group(1)
    rezept = (WURZEL / "snap" / "snapcraft.yaml").read_text(encoding="utf-8")
    assert re.search(r"(?m)^version: '([^']+)'$", rezept).group(1) == fassung


def test_snap_workflow_startet_bei_versionstags():
    text = (WURZEL / ".github" / "workflows" / "snap.yml").read_text(encoding="utf-8")
    assert "workflow_dispatch:" in text
    assert "push:" in text and "tags:" in text
    assert "'v*'" in text
