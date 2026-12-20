"""Regressionstest zum Paketquellen-Fehler vom 19./20.12.2026.

Der Tag-Bau von 3.145.229 zeigte: Check-Runs, die der workflow_dispatch-Lauf
per Checks-API anlegt, landen am Commit, aber nicht im statusCheckRollup des
PRs. Die Branch-Regel bleibt deshalb BLOCKED. Der Tag-Job legt nur noch den
PR an; das lokal angemeldete Veröffentlichungswerkzeug löst durch Schließen
und Wiederöffnen echte PR-Checks aus und mergt erst dann.
"""
from __future__ import annotations

from pathlib import Path

WORKFLOW = (Path(__file__).resolve().parents[1] / ".github" / "workflows" /
            "bauen.yml")


def test_apt_quelle_legt_pr_an_und_überlässt_merge_dem_werkzeug():
    text = WORKFLOW.read_text(encoding="utf-8")
    block = text.split("  apt_quelle:", 1)[1].split("\n  windows:", 1)[0]
    assert "gh pr create" in block
    assert "gh workflow run" not in block
    assert "check-runs" not in block
    assert "gh pr merge" not in block
    assert "checks: write" not in block
    assert "actions: write" not in block
    assert "Veröffentlichungswerkzeug" in block
