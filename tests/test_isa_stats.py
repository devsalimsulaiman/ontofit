import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_isa_stats_match_released_file(tmp_path):
    out = tmp_path / "isa.json"
    subprocess.run([sys.executable, str(ROOT / "scripts" / "isa_stats.py"), str(out)], check=True, capture_output=True)
    new = json.loads(out.read_text(encoding="utf-8"))
    old = json.loads((ROOT / "results" / "review" / "isa_stats.json").read_text(encoding="utf-8"))
    assert new == old
    assert new["sample"] == 100 and new["population_links"] == 2306
