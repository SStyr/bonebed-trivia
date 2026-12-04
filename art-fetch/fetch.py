"""Download candidate paleoart from Wikimedia Commons and shrink it (run by the fetch-art workflow).
Best candidate for every creature first; stops after a time budget so results are always saved."""
import hashlib, io, json, pathlib, time, urllib.error, urllib.parse, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
D = pathlib.Path(__file__).parent
UA = "BonebedTriviaBot/1.0 (non-commercial educational quiz; github.com/SStyr/bonebed-trivia)"
BUDGET = 50 * 60
t0 = time.time()
out = D / "images"; out.mkdir(exist_ok=True)
ok = fail = 0
for w in json.loads((D / "wanted.json").read_text()):
    if time.time() - t0 > BUDGET:
        print("time budget used up", flush=True); break
    f = out / w["out"]
    if f.exists():
        continue
    n = w["file"].replace(" ", "_"); h = hashlib.md5(n.encode()).hexdigest()
    url = f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}"
    for k in range(3):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read()
            im = Image.open(io.BytesIO(b))
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg
            im = im.convert("RGB"); im.thumbnail((1400, 1000)); im.save(f, quality=88)
            ok += 1; print("ok", w["creature"], w["rank"], n, flush=True); break
        except urllib.error.HTTPError as e:
            wait = int(e.headers.get("retry-after") or 30)
            print("http", e.code, "wait", wait, n, flush=True)
            if e.code == 404: break
            time.sleep(min(wait, 300))
        except Exception as e:
            print("error", n, e, flush=True); time.sleep(10)
    else:
        fail += 1
    time.sleep(2)
print("done ok", ok, "failed", fail, flush=True)
