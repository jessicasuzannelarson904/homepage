"""Pulls each provider's latest Instagram posts for the Gallery page.
Run weekly from the homepage folder, then rebuild the gallery:

    python3 _build/fetch_instagram.py .
    python3 _build/build_gallery.py .

How it works
- Uses the official Instagram API (Instagram API with Instagram Login). Each account must be a
  professional account (Business or Creator, free to switch in the Instagram app), and its owner
  has to approve access once to create a long-lived access token.
- Tokens are read from environment variables, never from files in the site folder:
      IG_TOKEN_THEJAXWAXLADY, IG_TOKEN_NAILSBYANGELINAB, IG_TOKEN_WAXBYKENNEDYJAX, IG_TOKEN_NAILTECHHANNAH
  (the handle in capitals, with anything that isn't a letter or number turned into _).
- Long-lived tokens last 60 days. Each run renews them, and Instagram hands back a NEW token each time,
  so the new one has to be saved. On GitHub, the workflow saves it back to the repository's secrets
  (that needs the GH_SECRETS_TOKEN secret; see .github/workflows/publish.yml). Renewal only happens when
  IG_REFRESHED_FILE is set, so a token is never renewed unless the new one can be saved.
- Each run also downloads the newest images into assets/instagram/<handle>/ (Instagram's own image links expire),
  and writes feeds/<handle>.json, which build_gallery.py reads.
- An account with no token, or that fails, is skipped and keeps its last saved posts."""
import json, os, re, sys, pathlib, urllib.request, urllib.parse

SITE = pathlib.Path(sys.argv[1])
HANDLES = ["thejaxwaxlady", "nailsbyangelinab", "waxbykennedyjax"]  # add "nailtechhannah" when Hannah is back
KEEP = 5          # posts shown per provider
API = "https://graph.instagram.com"


def env_name(handle):
    return "IG_TOKEN_" + re.sub(r"[^A-Za-z0-9]", "_", handle).upper()


def get_json(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


REFRESHED = os.environ.get("IG_REFRESHED_FILE")


def renew(handle, token):
    """Swap the token for a fresh 60-day one and record it so the workflow can save it.
    Instagram refuses tokens under 24 hours old; then we just keep using the current one."""
    if not REFRESHED:
        return token
    try:
        new = get_json(f"{API}/refresh_access_token?grant_type=ig_refresh_token&access_token={urllib.parse.quote(token)}")
    except Exception:
        return token
    fresh = new.get("access_token")
    if not fresh or fresh == token:
        return token
    print(f"::add-mask::{fresh}")   # hide it from GitHub's logs
    with open(REFRESHED, "a") as f:
        f.write(f"{env_name(handle)}\t{fresh}\n")
    return fresh


def fetch(handle, token):
    token = renew(handle, token)
    fields = "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp"
    data = get_json(f"{API}/me/media?fields={fields}&limit=20&access_token={urllib.parse.quote(token)}")
    out_dir = SITE / "assets" / "instagram" / handle
    out_dir.mkdir(parents=True, exist_ok=True)
    posts = []
    for m in data.get("data", []):
        img = m.get("thumbnail_url") if m.get("media_type") == "VIDEO" else m.get("media_url")
        if not img:
            continue
        local = out_dir / f'{m["id"]}.jpg'
        if not local.exists():
            urllib.request.urlretrieve(img, local)
        caption = (m.get("caption") or "").strip().splitlines()[0] if m.get("caption") else ""
        posts.append({
            "id": m["id"], "permalink": m["permalink"], "timestamp": m.get("timestamp", ""),
            "image": f"assets/instagram/{handle}/{m['id']}.jpg", "caption": caption[:140],
        })
        if len(posts) == KEEP:
            break
    # Remove downloaded images that are no longer shown.
    keep = {pathlib.Path(p["image"]).name for p in posts}
    for f in out_dir.glob("*.jpg"):
        if f.name not in keep:
            f.unlink()
    feeds = SITE / "feeds"
    feeds.mkdir(exist_ok=True)
    (feeds / f"{handle}.json").write_text(json.dumps({"handle": handle, "posts": posts}, indent=2))
    return len(posts)


for h in HANDLES:
    token = os.environ.get(env_name(h))
    if not token:
        print(f"@{h}: skipped, no {env_name(h)} set")
        continue
    try:
        print(f"@{h}: saved {fetch(h, token)} posts")
    except Exception as e:
        print(f"@{h}: failed ({e}); keeping the last saved posts")
