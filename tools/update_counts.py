"""Refresh public view counts for counts.json.

Safe by design:
- Reads public pages only, exactly as a logged-out visitor would. It never logs in,
  never uses anyone's cookies or passwords, and never likes, follows or posts.
- About one request per video every 2 days, with a pause between each.
- A number only ever goes up. If a fetch fails or looks wrong, the old number stays.
- It finds the videos to check by reading "tt:", "yt:" and "fb:" keys in the site's pages.
"""
import json, os, re, time, random, pathlib, sys, urllib.request
import yt_dlp

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILE = ROOT / "counts.json"
URL = {
    "tt": "https://www.tiktok.com/@_/video/{}",
    "yt": "https://www.youtube.com/shorts/{}",
    "fb": "https://www.facebook.com/reel/{}",
}

def keys_in_pages():
    found = set()
    for page in ROOT.glob("*.html"):
        found.update(re.findall(r'"((?:tt|yt|fb):[\w-]{6,})"', page.read_text(encoding="utf-8")))
    return sorted(found)

def parse_short(txt):
    m = re.search(r"([\d.,]+)\s*([KkMm]?)\s+views", txt or "")
    if not m:
        return None
    n = float(m.group(1).replace(",", ""))
    return int(n * {"k": 1e3, "m": 1e6}.get(m.group(2).lower(), 1))

def youtube_api(vid):
    # Optional: with a free YouTube Data API key saved as the repo secret YT_API_KEY,
    # YouTube numbers come from Google's official API (YouTube blocks anonymous page reads).
    key = os.environ.get("YT_API_KEY")
    if not key:
        return None
    url = f"https://www.googleapis.com/youtube/v3/videos?part=statistics&id={vid}&key={key}"
    with urllib.request.urlopen(url, timeout=30) as r:
        items = json.load(r).get("items") or []
    return int(items[0]["statistics"]["viewCount"]) if items else None

def fetch(key):
    kind, vid = key.split(":", 1)
    if kind == "yt" and os.environ.get("YT_API_KEY"):
        return youtube_api(vid)
    opts = {"quiet": True, "no_warnings": True, "skip_download": True, "noplaylist": True,
            "socket_timeout": 30, "extractor_retries": 1}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(URL[kind].format(vid), download=False)
    if kind == "fb":
        # Facebook shows a rounded figure ("1.4M views") in the page title; use that.
        return parse_short(info.get("title")) or parse_short(info.get("description"))
    return info.get("view_count")

def main():
    data = json.loads(FILE.read_text()) if FILE.exists() else {}
    views = data.setdefault("views", {})
    changed = []
    for key in keys_in_pages():
        try:
            new = fetch(key)
        except Exception as e:
            print(f"skip {key}: {str(e)[:120]}")
            new = None
        old = views.get(key)
        if isinstance(new, int) and new > 0 and (old is None or old <= new <= old * 50):
            if new != old:
                views[key] = new
                changed.append(f"{key}: {old} -> {new}")
        time.sleep(random.uniform(6, 12))
    if changed:
        data["updated"] = time.strftime("%Y-%m-%d")
        FILE.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n")
    print("\n".join(changed) or "no changes")

if __name__ == "__main__":
    sys.exit(main())
