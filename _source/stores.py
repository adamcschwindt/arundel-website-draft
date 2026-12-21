#!/usr/bin/env python3
"""Refresh the "Where to find our wine" store list from the staff Google My Map.

Run before build.py:  python3 _source/stores.py
 1. downloads the map's public KML (falls back to data/stores_kml.xml if offline)
 2. reads each Placemark's name + address
 3. looks up latitude/longitude with the free US Census geocoder (no key), politely, once per
    new address; answers are cached in data/stores_geocache.json
 4. writes data/stores.json = [{name, address, lat, lng}]  (lat/lng null if not found)
Staff keep editing the same Google map; the nightly build follows it.
"""
import json, re, sys, time, html, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
MID = "19cXMk7wOWzvuuWMHft8YhgZCR14LlaA"
KML_URL = f"https://www.google.com/maps/d/kml?mid={MID}&forcekml=1"
KML_FILE = DATA / "stores_kml.xml"
CACHE_FILE = DATA / "stores_geocache.json"
OUT_FILE = DATA / "stores.json"
GEO = "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress?benchmark=Public_AR_Current&format=json&address="
UA = {"User-Agent": "arundel-site-store-finder/1.0"}


def fetch(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except Exception as e:  # noqa
            last = e
            time.sleep(2 * (i + 1))
    raise last


def get_kml():
    try:
        raw = fetch(KML_URL)
        if b"<Placemark" not in raw:
            raise ValueError("no Placemarks in download")
        KML_FILE.write_bytes(raw)
        print("KML downloaded", len(raw), "bytes")
        return raw
    except Exception as e:  # noqa
        if KML_FILE.exists():
            print("KML download failed (%s); using saved data/stores_kml.xml" % e)
            return KML_FILE.read_bytes()
        raise SystemExit("KML download failed and no saved copy: %s" % e)


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(s or "")).strip()


def parse(raw):
    ns = {"k": "http://www.opengis.net/kml/2.2"}
    root = ET.fromstring(raw)
    out = []
    for pm in root.iter("{%s}Placemark" % ns["k"]):
        name = clean(pm.findtext("k:name", default="", namespaces=ns))
        addr = pm.findtext("k:address", default="", namespaces=ns)
        addr = clean(addr.replace("\n", ", ")).replace("PA, ", "PA ")
        if name and addr:
            out.append({"name": name, "address": addr})
    return out


def variants(addr):
    """The address as typed, then common short forms the Census geocoder likes better."""
    yield addr
    alt = re.sub(r"\bRt\.? ?(\d+)", r"Route \1", addr)
    alt = re.sub(r"\bWest\b", "W", alt)
    alt = re.sub(r"\bEast\b", "E", alt)
    alt = re.sub(r"\bHighway\b", "Hwy", alt)
    if alt != addr:
        yield alt


def geocode(addr):
    for v in variants(addr):
        data = json.loads(fetch(GEO + urllib.parse.quote(v), tries=2))
        m = data.get("result", {}).get("addressMatches", [])
        if m:
            c = m[0]["coordinates"]
            return {"lat": round(c["y"], 6), "lng": round(c["x"], 6)}
        time.sleep(1.0)
    return None


def main():
    stores = parse(get_kml())
    cache = json.loads(CACHE_FILE.read_text()) if CACHE_FILE.exists() else {}
    failed, looked = [], 0
    for s in stores:
        a = s["address"]
        if a not in cache or cache[a] is None:  # retry earlier misses too
            if looked:
                time.sleep(1.0)
            looked += 1
            try:
                cache[a] = geocode(a)
            except Exception as e:  # noqa
                print("geocode error", a, e)
                cache[a] = None
            CACHE_FILE.write_text(json.dumps(cache, indent=1, sort_keys=True))
        g = cache.get(a)
        s["lat"] = g["lat"] if g else None
        s["lng"] = g["lng"] if g else None
        if not g:
            failed.append("%s | %s" % (s["name"], a))
    OUT_FILE.write_text(json.dumps(stores, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("stores: %d  geocoded: %d  failed: %d  new lookups: %d" % (len(stores), len(stores) - len(failed), len(failed), looked))
    for f in failed:
        print("  NOT FOUND:", f)


if __name__ == "__main__":
    sys.exit(main())
