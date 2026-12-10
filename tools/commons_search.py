"""Busca candidatos en Wikimedia Commons y muestra licencia/autor."""
import json, sys, time, urllib.parse, urllib.request, urllib.error, re
UA = {"User-Agent": "car-encyclopedia-builder/1.0 (educational static site)"}
OK = re.compile(r"^(CC0|CC BY|CC-BY|Public domain|PD|GFDL)", re.I)
def api(**p):
    p.update(format="json", formatversion=2)
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    for i in range(6):
        try:
            time.sleep(1.5)
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA)))
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(10 * (i + 1))
    raise RuntimeError("rate limited")
def search(q, n=6):
    r = api(action="query", generator="search", gsrsearch=f"filetype:bitmap|drawing {q}", gsrnamespace=6,
            gsrlimit=n, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1200)
    out = []
    for pg in sorted(r.get("query", {}).get("pages", []), key=lambda x: x.get("index", 0)):
        ii = pg["imageinfo"][0]; m = ii.get("extmetadata", {})
        lic = m.get("LicenseShortName", {}).get("value", "")
        if not OK.match(lic): continue
        out.append((pg["title"], lic, ii["width"], ii["height"]))
    return out
if __name__ == "__main__":
    for q in sys.argv[1:]:
        print("##", q)
        for t in search(q): print("  ", *t)
