"""Regressionstest zum Paketquellen-Fehler vom 19.12.2026.

Der Tag-Bau von 3.145.228 hatte alle Release-Dateien erzeugt, aber der Job
„Paketquelle“ war rot: Seine per workflow_dispatch gestarteten Pflichtchecks
kamen nicht im PR an. Der Workflow muss die drei Pflichtnamen deshalb selbst
als Check-Runs am PR-Kopf belegen und erst nach mergeStateStatus CLEAN mergen.
"""
from __future__ import annotations

from pathlib import Path

WORKFLOW = (Path(__file__).resolve().parents[1] / ".github" / "workflows" /
            "bauen.yml")


def test_apt_quelle_belegt_die_drei_pflichtchecks_im_pr():
    text = WORKFLOW.read_text(encoding="utf-8")
    block = text.split("  apt_quelle:", 1)[1].split("\n  windows:", 1)[0]
    assert "checks: write" in block
    for name in ("Selbsttest (Tk unter xvfb)", "Selbsttest (Windows)",
                 "Linter (ruff)"):
        assert '"%s"' % name in block
    assert "check-runs" in block
    assert "mergeStateStatus" in block
    assert block.index("check-runs") < block.index('if [ "$STAND" != "CLEAN" ]')
