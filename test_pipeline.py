import json
from pathlib import Path

from pipeline import Inventory, build_clip_jobs


def test_inventory_claims_each_source_once(tmp_path: Path):
    inv = Inventory(tmp_path / "state.db")
    source = tmp_path / "episode.mp4"
    source.write_bytes(b"same source")

    first = inv.claim(source)
    second = inv.claim(source)

    assert first["status"] == "claimed"
    assert second["status"] == "duplicate"
    assert second["source_id"] == first["source_id"]


def test_build_clip_jobs_validates_and_maps_minimax_json(tmp_path: Path):
    payload = tmp_path / "hooks.json"
    payload.write_text(json.dumps({
        "clips": [
            {"start": 12.5, "end": 42.5, "hook": "A useful hook", "caption": "Short copy"}
        ]
    }))

    jobs = build_clip_jobs(payload, tmp_path / "ready")

    assert jobs == [{
        "index": 1,
        "start": 12.5,
        "duration": 30.0,
        "hook": "A useful hook",
        "caption": "Short copy",
        "output": str(tmp_path / "ready" / "clip-001.mp4"),
    }]
