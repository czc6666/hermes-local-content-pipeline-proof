#!/usr/bin/env python3
import hashlib
import json
import sqlite3
import subprocess
from pathlib import Path


class Inventory:
    def __init__(self, db_path: Path):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS sources (source_id TEXT PRIMARY KEY, path TEXT NOT NULL, status TEXT NOT NULL)"
        )
        self.conn.commit()

    def claim(self, source: Path) -> dict:
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        row = self.conn.execute(
            "SELECT source_id FROM sources WHERE source_id = ?", (digest,)
        ).fetchone()
        if row:
            return {"status": "duplicate", "source_id": digest}
        self.conn.execute(
            "INSERT INTO sources(source_id, path, status) VALUES (?, ?, 'claimed')",
            (digest, str(source)),
        )
        self.conn.commit()
        return {"status": "claimed", "source_id": digest}


def build_clip_jobs(payload_path: Path, output_dir: Path) -> list[dict]:
    data = json.loads(payload_path.read_text())
    output_dir.mkdir(parents=True, exist_ok=True)
    jobs = []
    for index, clip in enumerate(data["clips"], 1):
        start, end = float(clip["start"]), float(clip["end"])
        if end <= start:
            raise ValueError("clip end must be after start")
        jobs.append({
            "index": index,
            "start": start,
            "duration": round(end - start, 3),
            "hook": clip["hook"],
            "caption": clip["caption"],
            "output": str(output_dir / f"clip-{index:03d}.mp4"),
        })
    return jobs


def render_clip(source: Path, output: Path, start: float, duration: float) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    command = [
        "ffmpeg", "-y", "-ss", str(start), "-i", str(source), "-t", str(duration),
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart",
        str(output),
    ]
    subprocess.run(command, check=True, capture_output=True)
