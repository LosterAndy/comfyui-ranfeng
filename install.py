"""Install or verify Ranfeng model files using Python 3.10+ and curl."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MODELS = json.loads((ROOT / "models.json").read_text(encoding="utf8"))
VALID_DIRS = {"loras", "diffusion_models", "text_encoders", "vae", "upscale_models"}
VALID_SUFFIXES = {".safetensors", ".pth"}


def matches(path, spec):
    if not path.is_file() or path.stat().st_size != spec["bytes"]:
        return False
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest() == spec["sha256"]


def install(path, spec, check):
    if path.exists():
        if not matches(path, spec):
            raise ValueError(f"Different file, kept unchanged: {path}")
        return
    if check:
        raise ValueError(f"Missing: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    if not part.exists() or part.stat().st_size < spec["bytes"]:
        curl = shutil.which("curl.exe" if sys.platform == "win32" else "curl")
        if not curl:
            raise ValueError("Install curl or download the files manually")
        cmd = [curl, "--fail", "--location", "--proto", "=https", "--progress-bar",
               "--connect-timeout", "15", "--speed-limit", "1024", "--speed-time", "60",
               "--continue-at", "-", "--output", str(part)]
        for flags in (["--noproxy", "*"], ["--retry", "2"]):
            if subprocess.run(cmd + flags + [spec["url"]]).returncode == 0:
                break
        else:
            raise ValueError(f"Download interrupted. Re-run to resume: {part}")
    if not matches(part, spec):
        raise ValueError(f"Hash/size mismatch. Inspect and move aside before retrying: {part}")
    if path.exists():
        raise ValueError(f"Target appeared during download: {path}")
    part.rename(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comfyui", type=Path, help="ComfyUI folder containing main.py")
    parser.add_argument("--check", action="store_true", help="read-only verification")
    args = parser.parse_args()
    if not (args.comfyui / "main.py").is_file():
        parser.error("Point to the ComfyUI directory containing main.py")
    bad = 0
    for spec in MODELS:
        rel = Path(spec["path"])
        if len(rel.parts) != 2 or rel.parts[0] not in VALID_DIRS or rel.suffix not in VALID_SUFFIXES:
            parser.error(f"Invalid model path: {rel}")
        print(f"Checking {rel}", flush=True)
        try:
            install(args.comfyui / "models" / rel, spec, args.check)
        except (ValueError, OSError) as error:
            print(error, file=sys.stderr)
            bad += 1
    if bad:
        raise SystemExit(f"{bad} model(s) unavailable")
    print(f"{len(MODELS)} models verified. Open ranfeng.json in ComfyUI.")


if __name__ == "__main__":
    main()
