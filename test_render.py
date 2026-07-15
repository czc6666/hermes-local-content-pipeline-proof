from pathlib import Path
import json
import subprocess

from pipeline import render_clip


def test_render_clip_creates_vertical_h264_mp4(tmp_path: Path):
    source = tmp_path / "source.mp4"
    output = tmp_path / "ready" / "clip-001.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30",
        "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000",
        "-t", "4", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(source),
    ], check=True, capture_output=True)

    render_clip(source, output, start=0.0, duration=2.0)

    probe = subprocess.run([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(output)
    ], check=True, capture_output=True, text=True)
    streams = json.loads(probe.stdout)["streams"]
    video = next(stream for stream in streams if stream["codec_type"] == "video")
    audio = next(stream for stream in streams if stream["codec_type"] == "audio")
    assert (video["width"], video["height"], video["codec_name"]) == (1080, 1920, "h264")
    assert audio["codec_name"] == "aac"
