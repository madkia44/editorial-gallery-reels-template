#!/usr/bin/env python3
"""
Pre-render QA audit for Editorial Gallery Reels projects:
  1. Verifies balanced <div> / </div> tags in every composition HTML
  2. Verifies every <video> clip exists and its real duration >= data-duration
  3. Verifies zero leftover floating .brass-sconce elements
  4. Verifies every referenced local asset path exists on disk

Usage:
  python scripts/qa_audit.py --project ./template
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path


def probe_duration(video_path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(video_path),
        ]
    ).decode().strip()
    return float(out)


def audit(project_dir: Path) -> int:
    errors = 0
    html_files = [project_dir / "index.html"] + sorted((project_dir / "compositions").glob("*.html"))

    for html in html_files:
        if not html.exists():
            continue
        txt = html.read_text(encoding="utf-8")

        # 1. Balanced <div> tags
        opens = len(re.findall(r"<div\b", txt))
        closes = len(re.findall(r"</div>", txt))
        if opens != closes:
            print(f"[FAIL] {html.name}: unbalanced <div> tags (opens={opens}, closes={closes})")
            errors += 1

        # 2. Check no accidental floating sconce lamp
        if 'class="brass-sconce"' in txt:
            print(f"[FAIL] {html.name}: contains deprecated floating .brass-sconce element")
            errors += 1

        # Strip HTML comments so commented example tags don't trigger false positives
        clean_txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)

        # 3. Check <video> durations
        for m in re.finditer(
            r'<video\s+[^>]*id="([^"]+)"[^>]*src="([^"]+)"[^>]*data-duration="([^"]+)"',
            clean_txt,
        ):
            vid_id, src, ddur = m.groups()
            vpath = project_dir / src
            if not vpath.exists():
                print(f"[FAIL] {html.name} #{vid_id}: missing video file {src}")
                errors += 1
            else:
                real_dur = probe_duration(vpath)
                if real_dur + 0.05 < float(ddur):
                    print(f"[FAIL] {html.name} #{vid_id}: file duration {real_dur:.2f}s < data-duration {ddur}s")
                    errors += 1
                else:
                    print(f"[ OK ] {html.name} #{vid_id}: {real_dur:.2f}s >= {ddur}s")

        # 4. Check local image src references
        for m in re.finditer(r'src="(assets/[^"]+)"', clean_txt):
            rel = m.group(1)
            if not (project_dir / rel).exists():
                print(f"[FAIL] {html.name}: missing asset {rel}")
                errors += 1

    if errors == 0:
        print(f"\nQA AUDIT PASSED: {len(html_files)} composition file(s) clean.")
    else:
        print(f"\nQA AUDIT FAILED with {errors} error(s).")
    return errors


def main() -> None:
    ap = argparse.ArgumentParser(description="Pre-render QA audit for Editorial Gallery Reels")
    ap.add_argument("--project", required=True, type=Path, help="HyperFrames project root directory")
    args = ap.parse_args()
    sys.exit(1 if audit(args.project) else 0)


if __name__ == "__main__":
    main()
