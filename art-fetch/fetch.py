"""Download candidate paleoart from Wikimedia Commons and shrink it (run by the fetch-art workflow)."""
import hashlib, io, json, pathlib, time, urllib.parse, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = pathlib.Path(__file__).parent
UA = "BonebedTriviaBot/1.0 (non-commercial educational quiz; github.com/SStyr/bonebed-trivia)"
out = D / "images"; out.mkdir(exist_ok=True)
for w in json.loads((D / "wanted.json").read_text()):
    f = out / w["out"]
    if f.exists():
        continue
    n = w["file"].replace(" ", "_"); h = hashlib.md5(n.encode()).hexdigest()
    url = f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}"
    for k in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read()
            im = Image.open(io.BytesIO(b))
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg
            im = im.convert("RGB"); im.thumbnail((1400, 1000)); im.save(f, quality=88)
            print("ok", n, flush=True); break
        except Exception as e:
            print("retry", n, e, flush=True); time.sleep(15 * (k + 1))
    time.sleep(1)
