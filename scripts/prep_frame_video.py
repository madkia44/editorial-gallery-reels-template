#!/usr/bin/env python3
"""
Trim, crop out hardcoded subtitles or watermarks, strip audio, and re-encode a clean
30fps dense-keyframe MP4 ready to play live inside a HyperFrames .museum-frame.

Usage:
  python scripts/prep_frame_video.py \
    --in raw_media/doc.mp4 \
    --start 222.5 \
    --duration 6.5 \
    --crop 850:384:0:0 \
    --out template/assets/videos/clip_doc_1.mp4
"""
import argparse
import subprocess
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(description="Prepare clean subtitle-free MP4 for framed video playback")
    ap.add_argument("--in", dest="inp", required=True, type=Path, help="Source video file")
    ap.add_argument("--start", required=True, type=float, help="Start timestamp in seconds")
    ap.add_argument("--duration", required=True, type=float, help="Clip duration in seconds")
    ap.add_argument("--crop", default=None, help="Optional ffmpeg crop filter w:h:x:y (removes subs/watermarks)")
    ap.add_argument("--crf", type=int, default=18, help="H.264 CRF quality (default: 18)")
    ap.add_argument("--out", required=True, type=Path, help="Output MP4 path")
    args = ap.parse_args()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-ss", str(args.start), "-t", str(args.duration), "-i", str(args.inp), "-an"]
    if args.crop:
        cmd += ["-vf", f"crop={args.crop}"]
    cmd += [
        "-c:v", "libx264",
        "-crf", str(args.crf),
        "-preset", "veryfast",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-g", "15",
        "-movflags", "+faststart",
        str(args.out),
        "-loglevel", "warning",
    ]
    subprocess.run(cmd, check=True)
    print(f"Prepared clean framed clip: {args.out}")


if __name__ == "__main__":
    main()
