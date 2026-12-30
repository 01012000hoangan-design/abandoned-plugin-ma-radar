"""Zero-dependency WordPress plugin M&A telemetry CLI (calls public Edge auditor)."""
import json, sys, urllib.parse, urllib.request

def main() -> int:
    slug = (sys.argv[1] if len(sys.argv) > 1 else "classic-editor").strip()
    url = f"https://b2b-live-dom-auditor.autofactory-radar.workers.dev/v1/live/plugin-ma?slug={urllib.parse.quote(slug)}"
    req = urllib.request.Request(url, headers={"User-Agent": "plugin-ma-radar-cli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0 if data.get("ok") else 1

if __name__ == "__main__":
    raise SystemExit(main())
