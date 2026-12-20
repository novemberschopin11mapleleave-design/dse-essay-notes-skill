#!/usr/bin/env python3
"""Render a local HTML file to PDF using headless Chrome/Chromium/Edge."""
from __future__ import annotations
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def find_browser(explicit: str | None = None) -> str:
    if explicit:
        return explicit
    env = os.environ.get("CHROME_PATH") or os.environ.get("EDGE_PATH")
    if env:
        return env
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        str(Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft/Edge/Application/msedge.exe"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    # EdgeCore installs used on some Windows machines (versioned directory)
    for pattern in (
        r"C:\Program Files (x86)\Microsoft\EdgeCore\*\msedge.exe",
        r"C:\Program Files\Microsoft\EdgeCore\*\msedge.exe",
    ):
        import glob
        hits = sorted(glob.glob(pattern))
        if hits:
            return hits[-1]
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"):
        p = shutil.which(name)
        if p:
            return p
    raise SystemExit("Chrome/Edge not found. Pass --chrome <path> or set CHROME_PATH.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("pdf")
    ap.add_argument("--chrome")
    args = ap.parse_args()
    html = Path(args.html).resolve()
    pdf = Path(args.pdf).resolve()
    if not html.exists():
        raise SystemExit(f"HTML not found: {html}")
    pdf.parent.mkdir(parents=True, exist_ok=True)
    if pdf.exists():
        try:
            pdf.unlink()
        except PermissionError:
            raise SystemExit(f"PDF is open/locked; close it first: {pdf}")
    browser = find_browser(args.chrome)
    with tempfile.TemporaryDirectory(prefix="dse-notes-browser-") as ud:
        cmd = [
            browser,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            "--virtual-time-budget=8000",
            f"--user-data-dir={ud}",
            f"--print-to-pdf={pdf}",
            html.as_uri(),
        ]
        proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode != 0 or not pdf.exists():
            sys.stderr.write(proc.stderr[-1500:])
            raise SystemExit(f"PDF render failed (exit {proc.returncode})")
    print(f"PDF written: {pdf} ({pdf.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
