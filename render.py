"""Submit Ranfeng to an already running local ComfyUI."""
import argparse
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FRAMES = {
    "wide": (1280, 672),
    "landscape": (1280, 704),
    "portrait": (768, 1152),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8188)
    parser.add_argument("--prompt-file", type=Path, help="UTF-8 prompt")
    parser.add_argument("--seed", type=int, default=707392798)
    parser.add_argument("--frame", choices=FRAMES, default="wide")
    args = parser.parse_args()
    if not 0 <= args.seed < 2**53:
        parser.error("seed must be between 0 and 2^53-1")
    graph = json.loads((ROOT / "api.json").read_text(encoding="utf8"))
    ui = json.loads((ROOT / "ranfeng.json").read_text(encoding="utf8"))
    nodes = {n["id"]: n for n in ui["nodes"]}
    if args.prompt_file:
        prompt = args.prompt_file.read_text(encoding="utf-8-sig").strip()
        if not prompt:
            parser.error("empty prompt")
        graph["4"]["inputs"]["text"] = nodes[4]["widgets_values"][0] = prompt
    w, h = FRAMES[args.frame]
    graph["6"]["inputs"]["width"] = nodes[6]["widgets_values"][0] = w
    graph["6"]["inputs"]["height"] = nodes[6]["widgets_values"][1] = h
    nodes[6]["title"] = f"{w} x {h}"
    nodes[11]["title"] = f"Ranfeng / {w * 2} x {h * 2}"
    graph["7"]["inputs"]["seed"] = nodes[7]["widgets_values"][0] = args.seed
    client = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def request(path, payload=None):
        body = json.dumps(payload).encode() if payload else None
        url = f"http://127.0.0.1:{args.port}/{path}"
        req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
        try:
            with client.open(req, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            raise SystemExit(error.read().decode(errors="replace")[:3000]) from error
        except urllib.error.URLError as error:
            raise SystemExit(f"Cannot reach ComfyUI on port {args.port}: {error}") from error

    job = request("prompt", {"prompt": graph, "extra_data": {"extra_pnginfo": {"workflow": ui}}})
    pid = job["prompt_id"]
    print(f"Queued {pid}", flush=True)
    while True:
        time.sleep(3)
        result = request("history/" + pid).get(pid)
        if result:
            break
    if not result["status"]["completed"]:
        raise SystemExit(str(result["status"]["messages"])[-2000:])
    for image in result["outputs"]["11"]["images"]:
        print(Path("output") / image["subfolder"] / image["filename"])


if __name__ == "__main__":
    main()
