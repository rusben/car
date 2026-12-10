"""Descarga las imágenes elegidas de Wikimedia Commons y genera data/credits.json."""
import json, os, re, html, time, urllib.parse, urllib.request, urllib.error
UA = {"User-Agent": "car-encyclopedia-builder/1.0 (educational static site)"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = {
  "tesla": "Tesla Model 3 (2023) 1X7A1678.jpg",
  "enginebay": "93SE 4-dr Engine Bay 30.jpg",
  "benz": "Benz Patent Motorwagen 1886.jpg",
  "fordt": "Ford Model T Tourabout 6301591.jpg",
  "fourstroke": "4-Stroke-Engine-with-airflows.gif",
  "block": "Cylinder block for V6 Diesel.jpg",
  "crankshaft": "T27 crankshaft noBG.jpg",
  "piston": "Piston and Conn-rod for NISSAN VQ35DE by HKS 01.jpg",
  "camshaft": "Nockenwelle ani.gif",
  "dipstick": "Engine oil dipstick.JPG",
  "diesel": "Four stroke diesel engine animation.gif",
  "commonrail": "Bosch common rail injector.JPG",
  "carburetor": "Solex 31PIC7.jpg",
  "injector": "06A906036F Noozle of Fuel Injector.jpg",
  "manifold": "Manifold (Toyota 3A-U).JPG",
  "turbo": "Turbocharger.jpg",
  "catalyst": "Catalytic Converter Interior.jpg",
  "battery": "Lead-acid automotive battery, 55 Ah.jpg",
  "alternator": "Car alternator on a workbench surrounded by various auto parts in a garage setting.jpg",
  "sparkplug": "Spark plug 2.jpg",
  "coil": "Ignition coils.jpg",
  "starter": "Automobile starter.JPG",
  "clutch": "Clutchdisc.jpg",
  "gearbox": "Porsche-gearbox-cutaway.jpg",
  "dsg": "VW DSG transmission DTMB.jpg",
  "differential": "Differential Gear Box Model.jpg",
  "steering": "Rack-And-Pinion Steering Linkage.gif",
  "brakes": "Disc brakes.jpg",
  "macpherson": "Mcpherson strut.jpg",
  "tire": "Tire tread .jpg",
  "airbag": "Deployed dual airbags.jpeg",
  "seatbelt": "Car seat belt 20160810.jpg",
  "crashtest": "Crash-test-with-airbag-and-safty-belt.jpg",
  "charging": "Cologne Germany Electric-Car-Charging-Point-at-TUV-Rheinland-01.jpg",
  "evbattery": "Lithium-Ion Battery for BMW i3 - Battery Pack.JPG",
  "hybrid": "Toyota Hybrid Synergy Drive (1).jpg",
  "waymo": "Waymo self-driving car front view.gk.jpg",
  "lidar": "Ouster OS1-64 lidar point cloud of intersection of Folsom and Dore St, San Francisco.png",
}
def get(url):
    for i in range(6):
        try:
            time.sleep(2)
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA)).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(20 * (i + 1))
    raise RuntimeError(url)
def clean(s):
    s = re.sub(r"<[^>]+>", "", s or ""); return re.sub(r"\s+", " ", html.unescape(s)).strip()
os.makedirs(os.path.join(ROOT, "img"), exist_ok=True)
cp = os.path.join(ROOT, "data/credits.json")
old = json.load(open(cp)) if os.path.exists(cp) else {}
credits = {}
for key, name in IMAGES.items():
    q = urllib.parse.urlencode(dict(action="query", titles="File:" + name, prop="imageinfo",
        iiprop="url|extmetadata|mime", iiurlwidth=1400, format="json", formatversion=2))
    pg = json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"][0]
    ii = pg["imageinfo"][0]; m = ii["extmetadata"]
    gif = ii["mime"] == "image/gif"
    src = (ii["url"] if gif else ii.get("thumburl", ii["url"])).split("?")[0]
    ext = ".gif" if gif else (".png" if ii["mime"] == "image/png" and "thumburl" not in ii else os.path.splitext(src)[1].lower())
    if ext == ".jpeg": ext = ".jpg"
    fn = f"img/{key}{ext}"
    if os.path.exists(os.path.join(ROOT, fn)) and key in old:
        credits[key] = old[key]; continue
    open(os.path.join(ROOT, fn), "wb").write(get(src))
    credits[key] = dict(file=fn, title=name, author=clean(m.get("Artist", {}).get("value")) or "Desconocido",
        license=clean(m.get("LicenseShortName", {}).get("value")), license_url=m.get("LicenseUrl", {}).get("value", ""),
        source=ii["descriptionurl"], description=clean(m.get("ImageDescription", {}).get("value"))[:200])
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    json.dump(credits | {k: v for k, v in old.items() if k not in credits}, open(cp, "w"), ensure_ascii=False, indent=2)
    print(key, fn, credits[key]["license"], "|", credits[key]["author"][:60])
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
json.dump(credits, open(os.path.join(ROOT, "data/credits.json"), "w"), ensure_ascii=False, indent=2)
