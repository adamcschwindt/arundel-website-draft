#!/usr/bin/env python3
"""Resize the chosen photos into img/site/<slot-lowercase>.jpg (max 1600 px wide, JPEG q82).
Run by hand with the venv python (PIL needed); the nightly build does NOT run this.
Picks live outside the repo: ~/Desktop/Claude/Arundel Website Draft/img/picks/<SLOT>__<file>.jpg
Slots in BLOCKED never get a real image (performers or permission pending, or the photo
does not match the menu item): they stay gray boxes.
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps

REPO = Path(__file__).resolve().parent.parent
PICKS = Path.home() / "Desktop/Claude/Arundel Website Draft/img/picks"
EXTRA = {  # own graphics outside picks: slot -> file
    "MENU-SPECIALS-ART": Path.home() / "Claude/Projects/Remington Automation/sk-channel/attachments-2026-12-15/ARUNDEL-WINTER-SPECIALS-MENU-2026-12-17.jpg",
}
BLOCKED = {
    "EVENTS-SUNDAY", "EVENTS-FRIDAY",   # identifiable performers, permission pending (HOME-CARD-MUSIC OK by Adam 12/21)
    "MENU-NACHOS",     # photo is chicken nachos; menu item is pulled pork
    "MENU-FLATBREAD",  # photo is a pizza panini in a box, not a flatbread
    "MENU-PLATTER",    # photo is a veggie and cheese tray, not the meat and cheese platter
}

def save(src, slot):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    if im.width > 1600:
        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    out = REPO / "img/site" / (slot.lower() + ".jpg")
    im.save(out, "JPEG", quality=82, optimize=True, progressive=True)
    print(f"{slot:20s} {im.width}x{im.height} {out.stat().st_size//1024} KB")

done = []
for f in sorted(PICKS.glob("*__*.jpg")):
    slot = f.name.split("__")[0]
    if slot in BLOCKED:
        print("skip (blocked)", slot); continue
    save(f, slot); done.append(slot)
for slot, f in EXTRA.items():
    if f.exists():
        save(f, slot); done.append(slot)
print(len(done), "images written")
