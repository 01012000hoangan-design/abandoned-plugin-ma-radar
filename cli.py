"""Zero-dependency WordPress plugin M&A telemetry CLI (calls public Edge auditor)."""
import json, sys, urllib.parse, urllib.request

API_BASE = "https://b2b-live-dom-auditor.autofactory-radar.workers.dev/v1/live/plugin-ma?slug="

def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1].strip() in ("-h", "--help"):
        print("abandoned-plugin-ma-radar CLI — WordPress plugin staleness & M&A telemetry scorer")
        print("Usage: python cli.py [<slug>]  (default: classic-editor)")
        print(f"API Endpoint: {API_BASE}<slug>")
        print("Zero dependencies (Python 3.10+ stdlib). 0% PII.")
        return 0
    slug = (sys.argv[1] if len(sys.argv) > 1 else "classic-editor").strip()
    url = f"{API_BASE}{urllib.parse.quote(slug)}"
    req = urllib.request.Request(url, headers={"User-Agent": "plugin-ma-radar-cli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0 if data.get("ok") else 1

if __name__ == "__main__":
    raise SystemExit(main())
