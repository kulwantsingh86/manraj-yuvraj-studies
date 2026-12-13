#!/usr/bin/env python3
"""Build a YouTube lesson video from a chapter.yaml file.

Each slide becomes one picture (1920x1080) with spoken narration.
The video length of a slide follows the length of its narration.

Usage:
    python scripts/build_video.py chapters/01-some-chapter/chapter.yaml
    python scripts/build_video.py --all
    python scripts/build_video.py --all --no-audio     # quick test, silent
"""
import argparse
import glob
import os
import subprocess
import sys
import tempfile

import yaml
from PIL import Image, ImageDraw, ImageFont, features

W, H = 1920, 1080
OUT_DIR = "output"

FONT_CANDIDATES = [
    "fonts/NotoSansGurmukhi-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansGurmukhi-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansGurmukhi-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

THEMES = {
    "sunny": {"bg": "#FFF6D5", "band": "#FFB830", "text": "#2B2B52", "accent": "#E8505B"},
    "sky":   {"bg": "#E3F4FF", "band": "#3FA7F5", "text": "#1F2D4D", "accent": "#F28C28"},
    "leaf":  {"bg": "#EAF8E6", "band": "#4CB963", "text": "#1E3A2A", "accent": "#D9480F"},
}


def find_font():
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            if "Gurmukhi" not in path:
                print(f"WARNING: no Gurmukhi font found, using {path}. "
                      "Punjabi letters will not show correctly.", file=sys.stderr)
            return path
    sys.exit("No usable font found.")


FONT_PATH = None
LAYOUT = ImageFont.Layout.RAQM if features.check("raqm") else ImageFont.Layout.BASIC
if LAYOUT == ImageFont.Layout.BASIC:
    print("WARNING: libraqm missing; Gurmukhi vowel signs may be placed wrongly.", file=sys.stderr)


def font(size):
    return ImageFont.truetype(FONT_PATH, size, layout_engine=LAYOUT)


def wrap(draw, text, fnt, max_w):
    lines = []
    for para in str(text).split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        lines.append(line)
    return lines


def centered(draw, y, text, fnt, fill, max_w=W - 200, spacing=1.25):
    for line in wrap(draw, text, fnt, max_w):
        w = draw.textlength(line, font=fnt)
        draw.text(((W - w) / 2, y), line, font=fnt, fill=fill)
        y += int(fnt.size * spacing)
    return y


def render_slide(slide, chapter, path, number, total):
    theme = THEMES.get(slide.get("theme", chapter.get("theme", "sunny")), THEMES["sunny"])
    img = Image.new("RGB", (W, H), theme["bg"])
    d = ImageDraw.Draw(img)

    # top band with channel + chapter title
    d.rectangle([0, 0, W, 130], fill=theme["band"])
    d.text((60, 30), chapter.get("channel", "Manraj Yuvraj Studies"), font=font(52), fill="white")
    title = chapter.get("title", "")
    tw = d.textlength(title, font=font(52))
    d.text((W - 60 - tw, 30), title, font=font(52), fill="white")

    y = 190
    if slide.get("heading"):
        y = centered(d, y, slide["heading"], font(80), theme["text"]) + 20

    image_file = slide.get("image")
    if image_file:
        p = os.path.join(chapter["_dir"], image_file)
        pic = Image.open(p).convert("RGBA")
        pic.thumbnail((700, 520))
        if slide.get("big"):
            # letter on the left, picture on the right
            d.text((560 - d.textlength(slide["big"], font=font(380)) / 2, y - 40),
                   slide["big"], font=font(380), fill=theme["accent"])
            img.paste(pic, (1000, y), pic)
            y += 560
        else:
            img.paste(pic, ((W - pic.width) // 2, y), pic)
            y += pic.height + 30
    elif slide.get("big"):
        y = centered(d, y - 30, slide["big"], font(360), theme["accent"], spacing=1.1)

    if slide.get("text"):
        centered(d, max(y, 700), slide["text"], font(72), theme["text"])

    # page dots
    for i in range(total):
        cx = W / 2 + (i - (total - 1) / 2) * 34
        r = 10 if i == number else 7
        d.ellipse([cx - r, H - 50 - r, cx + r, H - 50 + r],
                  fill=theme["band"] if i == number else "#C8C8C8")
    img.save(path)


VOICES = {  # natural-sounding female voices (Microsoft Edge neural voices)
    "pa": "pa-IN-VaaniNeural",
    "hi": "hi-IN-SwaraNeural",
    "en": "en-IN-NeerjaNeural",
}


def make_audio(text, lang, path, voice=None, rate="-10%"):
    voice = voice or VOICES.get(lang)
    if voice:
        try:
            import asyncio
            import edge_tts
            asyncio.run(edge_tts.Communicate(text, voice, rate=rate).save(path))
            return
        except Exception as e:
            print(f"  edge-tts failed for voice={voice}: {e}; falling back to gTTS", file=sys.stderr)
    from gtts import gTTS
    for code in [lang, "hi"]:
        try:
            gTTS(text=text, lang=code, slow=True).save(path)
            return
        except Exception as e:  # language not supported or network hiccup
            print(f"  gTTS failed for lang={code}: {e}", file=sys.stderr)
    raise RuntimeError("Could not make narration audio")


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    return float(out.stdout.strip())


def build(chapter_file, no_audio=False):
    with open(chapter_file, encoding="utf-8") as f:
        chapter = yaml.safe_load(f)
    chapter["_dir"] = os.path.dirname(chapter_file)
    slug = os.path.basename(chapter["_dir"])
    slides = chapter["slides"]
    lang = chapter.get("narration_language", "pa")
    os.makedirs(OUT_DIR, exist_ok=True)
    print(f"Building {slug}: {len(slides)} slides")

    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, slide in enumerate(slides):
            png = os.path.join(tmp, f"s{i:03d}.png")
            mp4 = os.path.join(tmp, f"s{i:03d}.mp4")
            render_slide(slide, chapter, png, i, len(slides))
            if i == 0:
                Image.open(png).convert("RGB").resize((1280, 720)).save(
                    os.path.join(OUT_DIR, f"{slug}-thumbnail.jpg"), quality=90)

            pause = float(slide.get("pause", 1.0))
            narration = (slide.get("narration") or "").strip()
            if narration and not no_audio:
                mp3 = os.path.join(tmp, f"s{i:03d}.mp3")
                make_audio(narration, slide.get("narration_language", lang), mp3,
                           voice=slide.get("voice", chapter.get("voice")),
                           rate=chapter.get("voice_speed", "-10%"))
                length = duration(mp3) + pause
                cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", mp3,
                       "-af", f"apad=pad_dur={pause}", "-t", f"{length:.2f}"]
            else:
                length = float(slide.get("duration", 3 if no_audio else 4))
                cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png,
                       "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{length:.2f}"]
            cmd += ["-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "128k", mp4]
            subprocess.run(cmd, check=True)
            parts.append(mp4)
            print(f"  slide {i + 1}/{len(slides)} done ({length:.1f}s)")

        listing = os.path.join(tmp, "list.txt")
        with open(listing, "w") as f:
            f.writelines(f"file '{p}'\n" for p in parts)
        out = os.path.join(OUT_DIR, f"{slug}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", listing, "-c", "copy", "-movflags", "+faststart", out], check=True)

    # text for the YouTube description box
    with open(os.path.join(OUT_DIR, f"{slug}-description.txt"), "w", encoding="utf-8") as f:
        f.write(chapter.get("youtube_title", chapter.get("title", slug)) + "\n\n")
        f.write(chapter.get("youtube_description", "").strip() + "\n")
    print(f"Done: {out}")


def main():
    global FONT_PATH
    ap = argparse.ArgumentParser()
    ap.add_argument("chapters", nargs="*", help="chapter.yaml files")
    ap.add_argument("--all", action="store_true", help="build every chapter")
    ap.add_argument("--no-audio", action="store_true", help="silent test build")
    args = ap.parse_args()
    files = sorted(glob.glob("chapters/*/chapter.yaml")) if args.all else args.chapters
    if not files:
        sys.exit("No chapters given.")
    FONT_PATH = find_font()
    for f in files:
        build(f, args.no_audio)


if __name__ == "__main__":
    main()
