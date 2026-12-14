#!/usr/bin/env python3
"""Build a YouTube lesson video from a chapter.yaml file.

Slide kinds
  normal slide : heading / big / text / image + narration (one still picture)
  write slide  : `write: "ੳ"` + `steps:` — the letter is drawn stroke by stroke,
                 each step with its own narration, timed to the voice.

Usage:
    python scripts/build_video.py chapters/01-oorha/chapter.yaml
    python scripts/build_video.py --all
    python scripts/build_video.py --all --no-audio     # quick silent test
"""
import argparse
import unicodedata
import glob
import os
import subprocess
import sys
import tempfile

import numpy as np
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageColor, ImageDraw, ImageFont, features

W, H = 1920, 1080
FPS = 30
OUT_DIR = "output"

FONT_CANDIDATES = [
    # FreeSans Bold with the dot of ਗ਼ ਫ਼ ਲ਼ under the letter (scripts/fix_font.py)
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "FreeSansBold-Punjabi.ttf"),
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    "fonts/NotoSansGurmukhi-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansGurmukhi-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansGurmukhi-Regular.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
# The writing animation's stroke paths are traced on this font's letter shapes.
WRITE_FONT = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"

THEMES = {
    "sunny": {"bg": "#FFF6D5", "band": "#FFB830", "text": "#2B2B52", "accent": "#E8505B"},
    "sky":   {"bg": "#E3F4FF", "band": "#3FA7F5", "text": "#1F2D4D", "accent": "#F28C28"},
    "leaf":  {"bg": "#EAF8E6", "band": "#4CB963", "text": "#1E3A2A", "accent": "#D9480F"},
}

VOICES = {  # natural-sounding female voices (Microsoft Edge neural voices)
    "pa": "pa-IN-VaaniNeural",
    "hi": "hi-IN-SwaraNeural",
    "en": "en-IN-NeerjaNeural",
}

FONT_PATH = None
LAYOUT = ImageFont.Layout.RAQM if features.check("raqm") else ImageFont.Layout.BASIC
if LAYOUT == ImageFont.Layout.BASIC:
    print("WARNING: libraqm missing; Gurmukhi vowel signs may be placed wrongly.", file=sys.stderr)


def find_font():
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            if "FreeSans" not in path:
                print(f"NOTE: FreeSans Bold not found, using {path}. "
                      "Install fonts-freefont-ttf for the intended look.", file=sys.stderr)
            return path
    sys.exit("No usable font found.")


def font(size, path=None):
    return ImageFont.truetype(path or FONT_PATH, size, layout_engine=LAYOUT)


# ---------------------------------------------------------------- drawing --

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


def centered(draw, y, text, fnt, fill, max_w=W - 200, spacing=1.3):
    for line in wrap(draw, text, fnt, max_w):
        w = draw.textlength(line, font=fnt)
        draw.text(((W - w) / 2, y), line, font=fnt, fill=fill)
        y += int(fnt.size * spacing)
    return y


def centered_ink(draw, top, text, fnt, fill, gap=1.15, line_gap=None):
    """Centre each line horizontally; put the top of the ink at `top`. Returns bottom.
    line_gap (x font size) gives every line the same height, for grids of letters."""
    y = top
    lines = str(text).split("\n")
    shift = min(draw.textbbox((0, 0), ln, font=fnt)[1] for ln in lines)  # same baseline grid
    for line in lines:
        bb = draw.textbbox((0, 0), line, font=fnt)
        dy = shift if line_gap else bb[1]
        draw.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y - dy), line, font=fnt, fill=fill)
        y += int(fnt.size * line_gap) if line_gap else int((bb[3] - bb[1]) * gap)
    return y


def theme_of(slide, chapter):
    return THEMES.get(slide.get("theme", chapter.get("theme", "sunny")), THEMES["sunny"])


def base_canvas(slide, chapter, number, total):
    theme = theme_of(slide, chapter)
    img = Image.new("RGB", (W, H), theme["bg"])
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 130], fill=theme["band"])
    title = chapter.get("title", "")
    if chapter.get("channel"):  # optional; the lesson videos leave it out
        d.text((60, 30), chapter["channel"], font=font(52), fill="white")
        tw = d.textlength(title, font=font(52))
        d.text((W - 60 - tw, 30), title, font=font(52), fill="white")
    else:
        centered(d, 30, title, font(52), "white")
    if total <= 15:  # page dots
        for i in range(total):
            cx = W / 2 + (i - (total - 1) / 2) * 34
            r = 10 if i == number else 7
            d.ellipse([cx - r, H - 50 - r, cx + r, H - 50 + r],
                      fill=theme["band"] if i == number else "#C8C8C8")
    else:  # long videos: a thin progress bar
        d.rounded_rectangle([200, H - 44, W - 200, H - 32], radius=6, fill="#DDD6C6")
        d.rounded_rectangle([200, H - 44, 200 + (W - 400) * (number + 1) / total, H - 32],
                            radius=6, fill=theme["band"])
    return img, d, theme


EMOJI_FONTS = ["/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",
               "/usr/share/fonts/noto/NotoColorEmoji.ttf"]


def emoji_image(e, size):
    """Render an emoji (Noto Color Emoji, free OFL font) as an RGBA picture `size` px tall."""
    path = next((p for p in EMOJI_FONTS if os.path.exists(p)), None)
    if not path:
        return None
    f = ImageFont.truetype(path, 109, layout_engine=LAYOUT)
    tmp = Image.new("RGBA", (400, 200), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((10, 10), e, font=f, embedded_color=True)
    box = tmp.getbbox()
    if not box:
        return None
    pic = tmp.crop(box)
    return pic.resize((int(pic.width * size / pic.height), size), Image.LANCZOS)


# Gurmukhi signs that belong to the letter before them (vowel signs, tippi, bindi, addak, nukta, virama)
MARKS = set("\u0a3c\u0a3e\u0a3f\u0a40\u0a41\u0a42\u0a47\u0a48\u0a4b\u0a4c\u0a4d\u0a70\u0a02\u0a71\u0a75\u0a51")
# the three vowel-bearers appear in words as their own vowel letters
CARRIERS = {"ੳ": "ਉਊਓੳ", "ਅ": "ਅਆਐਔ", "ੲ": "ਇਈਏੲ"}


def cluster_span(word, letter):
    """(start, end) of the written cluster in `word` that holds `letter` — e.g. ਤਿ in ਤਿਤਲੀ,
    ਇੰ in ਇੰਜਣ — so it can be coloured without touching the rest of the word."""
    letter = letter or word[0]
    base = letter.replace("\u0a3c", "")
    i = word.find(letter)
    if i < 0:
        i = next((k for k, c in enumerate(word) if c in CARRIERS.get(base, base)), 0)
    j = i + 1
    while j < len(word) and (word[j] in MARKS or unicodedata.category(word[j]) in ("Mn", "Mc")
                              or word[j - 1] in "\u0a4d\u094d"):
        j += 1
    return i, j


def ink_block(text, fnt, fill, line_gap=None):
    """Text drawn on a transparent layer, cropped to its ink."""
    layer = Image.new("RGBA", (W, int(fnt.size * 1.6 * (str(text).count("\n") + 1)) + 40), (0, 0, 0, 0))
    centered_ink(ImageDraw.Draw(layer), 20, text, fnt, fill, line_gap=line_gap)
    box = layer.getbbox()
    return layer.crop(box) if box else None


def word_block(word, letter, fnt, color, accent):
    """The word in `color`, with only the cluster holding `letter` in `accent`."""
    i, j = cluster_span(word, letter)
    layer = Image.new("L", (W, int(fnt.size * 2)), 0)
    dl = ImageDraw.Draw(layer)
    x0 = (W - dl.textlength(word, font=fnt)) / 2
    dl.text((x0, fnt.size * 0.3), word, font=fnt, fill=255)
    # the part before the cluster and the cluster itself, drawn alone, tell which pixels are the cluster
    pre = Image.new("L", layer.size, 0)
    ImageDraw.Draw(pre).text((x0, fnt.size * 0.3), word[:j], font=fnt, fill=255)
    pre0 = Image.new("L", layer.size, 0)
    if i:
        ImageDraw.Draw(pre0).text((x0, fnt.size * 0.3), word[:i], font=fnt, fill=255)
    m_all, m_pre, m_pre0 = (np.array(m) > 0 for m in (layer, pre, pre0))
    hi = m_all & m_pre & ~m_pre0
    rgba = np.zeros(layer.size[::-1] + (4,), np.uint8)
    rgba[..., :3] = np.array(ImageColor.getrgb(color), np.uint8)
    rgba[hi, :3] = np.array(ImageColor.getrgb(accent), np.uint8)
    rgba[..., 3] = np.array(layer)
    img = Image.fromarray(rgba, "RGBA")
    return img.crop(img.getbbox())


def text_block(text, fnt, fill, max_w=W - 200, spacing=1.25):
    lines = wrap(ImageDraw.Draw(Image.new("L", (1, 1))), text, fnt, max_w)
    layer = Image.new("RGBA", (W, int(fnt.size * spacing * len(lines) + fnt.size)), (0, 0, 0, 0))
    centered(ImageDraw.Draw(layer), int(fnt.size * 0.2), text, fnt, fill, max_w=max_w, spacing=spacing)
    return layer.crop(layer.getbbox())


def _scaled(im, k):
    return im if k >= 0.999 else im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)


def render_slide(slide, chapter, number, total):
    """Heading, picture/letter, word and sentence are each measured, then stacked with gaps,
    shrunk together if they would not fit — so nothing can ever overlap."""
    img, d, theme = base_canvas(slide, chapter, number, total)
    top, bottom, gap = 160, H - 80, 45
    blocks = []  # (image, kind)
    if slide.get("heading"):
        blocks.append((text_block(slide["heading"], font(84), theme["text"]), "fixed"))

    pic = None
    if slide.get("emoji"):
        pic = emoji_image(slide["emoji"], int(slide.get("emoji_size", 420)))
    elif slide.get("image"):
        pic = Image.open(os.path.join(chapter["_dir"], slide["image"])).convert("RGBA")
    big = None
    if slide.get("big"):
        size = int(slide.get("big_size", 380 if pic is not None else 360))
        big = ink_block(slide["big"], font(size), theme["accent"], line_gap=slide.get("line_gap"))
    media = None
    if pic is not None and big is not None:  # letter on the left, picture on the right
        pic.thumbnail((700, 480))
        big = _scaled(big, min(1.0, 480 / big.height, 600 / big.width))
        h = max(pic.height, big.height)
        media = Image.new("RGBA", (big.width + 160 + pic.width, h), (0, 0, 0, 0))
        media.paste(big, (0, (h - big.height) // 2), big)
        media.paste(pic, (big.width + 160, (h - pic.height) // 2), pic)
    elif pic is not None:
        pic.thumbnail((900, 520))
        media = pic
    elif big is not None:
        media = big
    if media is not None:
        blocks.append((media, "media"))
    if slide.get("rows") or slide.get("options"):  # maths drawings (scripts/maths_visuals.py)
        import maths_visuals as mv
        ctx = mv.Ctx(font, emoji_image, theme)
        rb = mv.rows_block(ctx, slide.get("rows"))
        if rb is not None:
            blocks.append((rb, "media"))
        if slide.get("options"):  # answer choices stay big; the drawing shrinks first
            blocks.append((mv.options_row(ctx, slide["options"], slide.get("answer")), "word"))

    if slide.get("word"):
        wf = font(int(slide.get("word_size", 130 if media is not None else 230)))
        blocks.append((word_block(slide["word"], slide.get("first"), wf, theme["text"], theme["accent"]),
                       "word"))
    if slide.get("text"):
        blocks.append((text_block(slide["text"], font(int(slide.get("text_size", 72))), theme["text"]), "text"))

    blocks = [(b, k) for b, k in blocks if b is not None]
    need = lambda: sum(b.height for b, _ in blocks) + gap * (len(blocks) - 1)
    for kinds in (("media",), ("media", "word"), ("media", "word", "text")):
        over = need() - (bottom - top)
        if over <= 0:
            break
        part = sum(b.height for b, k in blocks if k in kinds)
        k = max(0.4, 1 - over / max(1, part))
        blocks = [(_scaled(b, k) if kk in kinds else b, kk) for b, kk in blocks]
    y = top
    if blocks and blocks[0][1] == "fixed":  # heading stays at the top, the rest is centred below it
        b = blocks.pop(0)[0]
        img.paste(b, ((W - b.width) // 2, y), b)
        y += b.height + gap
    rest = sum(b.height for b, _ in blocks) + gap * max(0, len(blocks) - 1)
    y += max(0, (bottom - y - rest) // 2)
    for b, _ in blocks:
        img.paste(b, ((W - b.width) // 2, y), b)
        y += b.height + gap
    return img


# ------------------------------------------------------------------ audio --

# ---- AI4Bharat Indic Parler-TTS (free, open source; Punjabi voices Divjot / Gurpreet) ----
PARLER_MODEL = "ai4bharat/indic-parler-tts"
PARLER_STYLE = ("{speaker} speaks in a warm, cheerful and gentle tone at a slow, clear pace, "
                "like a kind teacher talking to small children. Very clear audio, close recording, "
                "no background noise.")
_parler = None
_parler_broken = False


def parler_say(text, speaker, path, style=None):
    """Speak `text` sentence by sentence with Indic Parler-TTS; write a WAV file."""
    global _parler
    import re
    import soundfile as sf
    import torch
    if _parler is None:
        from parler_tts import ParlerTTSForConditionalGeneration
        from transformers import AutoTokenizer
        token = (os.environ.get("HF_TOKEN") or "").strip() or None  # ignore stray spaces/newlines
        torch.set_num_threads(os.cpu_count() or 4)
        model = ParlerTTSForConditionalGeneration.from_pretrained(
            PARLER_MODEL, token=token, low_cpu_mem_usage=True).eval()
        _parler = (model, AutoTokenizer.from_pretrained(PARLER_MODEL, token=token),
                   AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path),
                   model.config.sampling_rate)
        print("  Indic Parler-TTS loaded", file=sys.stderr)
    model, tok, desc_tok, sr = _parler
    desc = desc_tok((style or PARLER_STYLE).format(speaker=speaker), return_tensors="pt")
    parts = [p for p in re.split(r"(?<=[।?!.])\s+", text.strip()) if p]
    gap = np.zeros(int(sr * 0.3), dtype=np.float32)
    chunks = []
    with torch.inference_mode():
        for i, sent in enumerate(parts):
            torch.manual_seed(7)
            prompt = tok(sent, return_tensors="pt")
            audio = model.generate(input_ids=desc.input_ids, attention_mask=desc.attention_mask,
                                   prompt_input_ids=prompt.input_ids,
                                   prompt_attention_mask=prompt.attention_mask)
            if i:
                chunks.append(gap)
            chunks.append(audio.cpu().numpy().squeeze().astype(np.float32))
    audio = np.concatenate(chunks)
    audio = audio / (float(np.max(np.abs(audio))) or 1.0) * 0.9
    sf.write(path, audio, sr)


# ---- AI4Bharat VITS (Rasa) — small and fast; Punjabi speakers PAN_F (15) / PAN_M (16) ----
VITS_MODEL = "ai4bharat/vits_rasa_13"
VITS_SPEAKERS = {"PAN_F": 15, "PAN_M": 16}
VITS_STYLES = {"ALEXA": 0, "BOOK": 3, "CONV": 4, "HAPPY": 8, "NEWS": 10, "UMANG": 15, "WIKI": 16}
_vits = None


def vits_say(text, speaker, path, style=None):
    global _vits
    import soundfile as sf
    import torch
    if _vits is None:
        from transformers import AutoModel, AutoTokenizer
        token = (os.environ.get("HF_TOKEN") or "").strip() or None
        model = AutoModel.from_pretrained(VITS_MODEL, trust_remote_code=True, token=token).eval()
        tok = AutoTokenizer.from_pretrained(VITS_MODEL, trust_remote_code=True, token=token)
        _vits = (model, tok)
        print("  AI4Bharat VITS loaded", file=sys.stderr)
    model, tok = _vits
    spk = VITS_SPEAKERS.get(str(speaker), speaker if isinstance(speaker, int) else 15)
    sty = VITS_STYLES.get(str(style or "BOOK").upper(), 3)
    with torch.inference_mode():
        ids = tok(text=text, return_tensors="pt")["input_ids"]
        out = model(ids, speaker_id=spk, emotion_id=sty)
    audio = out.waveform.squeeze().cpu().numpy().astype(np.float32)
    audio = audio / (float(np.max(np.abs(audio))) or 1.0) * 0.9
    sf.write(path, audio, model.config.sampling_rate)


def make_audio(text, lang, path, voice=None, rate="-10%", engine="edge", style=None):
    """Write narration to `path` (no extension); return the file actually written."""
    global _parler_broken
    if engine == "vits":
        try:
            vits_say(text, voice or "PAN_F", path + ".wav", style)
            return path + ".wav"
        except Exception as e:
            print(f"  VITS failed ({type(e).__name__}: {e}); using Google voice", file=sys.stderr)
            from gtts import gTTS
            gTTS(text=text, lang=lang).save(path + ".mp3")
            return path + ".mp3"
    if engine == "google":
        from gtts import gTTS
        gTTS(text=text, lang=lang).save(path + ".mp3")
        return path + ".mp3"
    if engine == "parler" and not _parler_broken:
        try:
            parler_say(text, voice or "Divjot", path + ".wav", style)
            return path + ".wav"
        except Exception as e:
            print(f"  Indic Parler-TTS failed ({type(e).__name__}: {e}); using Google voice", file=sys.stderr)
            _parler_broken = True
    if engine == "parler":
        path_mp3 = path + ".mp3"
        from gtts import gTTS
        gTTS(text=text, lang=lang if lang != "pa" else "pa").save(path_mp3)
        return path_mp3
    path = path + ".mp3"
    voice = voice or VOICES.get(lang)
    if voice:
        try:
            import asyncio
            import edge_tts
            asyncio.run(edge_tts.Communicate(text, voice, rate=rate).save(path))
            return path
        except Exception as e:
            print(f"  edge-tts unavailable ({type(e).__name__}); using Google voice", file=sys.stderr)
    from gtts import gTTS
    for code in [lang, "hi"]:
        try:
            gTTS(text=text, lang=code, slow=False).save(path)
            return path
        except Exception as e:
            print(f"  gTTS failed for lang={code}: {e}", file=sys.stderr)
    raise RuntimeError("Could not make narration audio")


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    return float(out.stdout.strip())


class Narrator:
    def __init__(self, chapter, tmp, no_audio):
        self.chapter, self.tmp, self.no_audio, self.n = chapter, tmp, no_audio, 0

    def say(self, text, slide, default_len=3.0):
        """Return (mp3 path or None, length in seconds)."""
        text = (text or "").strip()
        if not text or self.no_audio:
            return None, float(slide.get("duration", default_len))
        self.n += 1
        base = os.path.join(self.tmp, f"a{self.n:03d}")
        audio = make_audio(text, slide.get("narration_language", self.chapter.get("narration_language", "pa")),
                           base, voice=slide.get("voice", self.chapter.get("voice")),
                           rate=self.chapter.get("voice_speed", "-10%"),
                           engine=slide.get("tts_engine", self.chapter.get("tts_engine", "edge")),
                           style=slide.get("voice_style", self.chapter.get("voice_style")))
        return audio, duration(audio)


AUDIO_OUT = ["-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "128k"]
VIDEO_OUT = ["-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS)]


def audio_input(mp3, length, pause):
    if mp3:
        return ["-i", mp3], ["-af", f"apad=pad_dur={pause + 1}"]
    return ["-f", "lavfi", "-t", f"{length + pause:.2f}", "-i", "anullsrc=r=44100:cl=stereo"], []


def still_segment(png, mp3, length, pause, out, zoom=False):
    total = length + pause
    a_in, a_f = audio_input(mp3, length, pause)
    vf = ["-vf", "scale=3840:2160,zoompan=z='min(1+0.0003*on,1.04)':x='iw/2-(iw/zoom/2)':"
          f"y='ih/2-(ih/zoom/2)':d={int(total * FPS) + 5}:s={W}x{H}:fps={FPS}"] if zoom else []
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", png,
           *a_in, *vf, *a_f, "-t", f"{total:.2f}", *VIDEO_OUT, "-tune", "stillimage", *AUDIO_OUT, out]
    subprocess.run(cmd, check=True)


def frames_segment(frames_iter, n_frames, mp3, length, pause, out):
    a_in, a_f = audio_input(mp3, length, pause)
    total = n_frames / FPS
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *a_in, *a_f, "-t", f"{total:.2f}",
           *VIDEO_OUT, *AUDIO_OUT, out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fr in frames_iter:
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("ffmpeg failed")


# ------------------------------------------------------ writing animation --

def _letter_mask(letter, size, top):
    wf = ImageFont.truetype(WRITE_FONT if os.path.exists(WRITE_FONT) else FONT_PATH, size,
                            layout_engine=LAYOUT)
    bb = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), letter, font=wf)
    gw, gh = bb[2] - bb[0], bb[3] - bb[1]
    ox, oy = (W - gw) // 2, top
    mask_img = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask_img).text((ox - bb[0], oy - bb[1]), letter, font=wf, fill=255)
    return mask_img, np.array(mask_img) > 127, ox, oy, gw, gh


def _manual_order(steps, mask, ox, oy, gw, gh):
    """Stroke paths given in the chapter (0..1 letter-box coordinates)."""
    pts, owner = [], []
    for si, st in enumerate(steps):
        path = np.array(st["path"], dtype=float)
        path[:, 0] = ox + path[:, 0] * gw
        path[:, 1] = oy + path[:, 1] * gh
        dense = []
        for a, b in zip(path[:-1], path[1:]):
            n = max(2, int(np.hypot(*(b - a)) / 4))
            dense.extend(a + (b - a) * t for t in np.linspace(0, 1, n, endpoint=False))
        dense.append(path[-1])
        pts.extend(dense)
        owner.extend((si, k / max(1, len(dense) - 1)) for k in range(len(dense)))
    pts = np.array(pts)
    owner_step = np.array([o[0] for o in owner])
    owner_t = np.array([o[1] for o in owner])
    ys, xs = np.nonzero(mask)
    n_steps = len(steps)
    best_d = np.full((n_steps, len(xs)), np.inf)
    best_i = np.zeros((n_steps, len(xs)), dtype=int)
    for si in range(n_steps):
        idx = np.nonzero(owner_step == si)[0]
        sp = pts[idx]
        for c in range(0, len(xs), 20000):
            dx = xs[c:c + 20000, None] - sp[None, :, 0]
            dy = ys[c:c + 20000, None] - sp[None, :, 1]
            dd = dx * dx + dy * dy
            k = np.argmin(dd, axis=1)
            best_d[si, c:c + 20000] = np.sqrt(dd[np.arange(len(k)), k])
            best_i[si, c:c + 20000] = idx[k]
    radius = 0.065 * gh
    inside = best_d <= radius
    pix_step = np.where(inside.any(axis=0), np.argmax(inside, axis=0), np.argmin(best_d, axis=0))
    pix_t = owner_t[best_i[pix_step, np.arange(len(xs))]]
    pens = [pts[owner_step == si] for si in range(n_steps)]
    return ys, xs, pix_step, pix_t, pens


def _auto_order(mask, ox, oy, gw, gh):
    """Work out a writing order for any letter: the top line (if any) left to right,
    then the rest of the letter traced along its centre line, top part first."""
    from scipy import ndimage
    from skimage.morphology import skeletonize
    ys_all, xs_all = np.nonzero(mask)
    t_map = np.full(mask.shape, np.nan)
    pen = []
    # 1) headline: a band of rows near the top that runs across most of the letter
    rows = mask[oy:oy + int(gh * 0.5), ox:ox + gw].sum(axis=1)
    band = np.nonzero(rows >= 0.6 * gw)[0]
    head = np.zeros_like(mask)
    if len(band):
        r0, r1 = band[0], band[0]
        while r1 + 1 < len(rows) and rows[r1 + 1] >= 0.6 * gw:
            r1 += 1
        head[oy + r0 - 2:oy + r1 + 3, :] = True
        head &= mask
        hy, hx = np.nonzero(head)
        x0, x1 = hx.min(), hx.max()
        t_map[hy, hx] = 0.25 * (hx - x0) / max(1, x1 - x0)
        cy = (oy + r0 + oy + r1) / 2
        pen.extend((x, cy, 0.25 * i / 39) for i, x in enumerate(np.linspace(x0, x1, 40)))
    t0 = 0.25 if len(band) else 0.0
    # 2) the rest, along the skeleton
    body = mask & ~head
    skel = skeletonize(body)
    order = []
    seen = np.zeros_like(skel)
    lab, n = ndimage.label(skel, structure=np.ones((3, 3)))
    comps = sorted(range(1, n + 1), key=lambda c: (np.nonzero(lab == c)[0].min(), np.nonzero(lab == c)[1].min()))
    nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for c in comps:
        cy_, cx_ = np.nonzero(lab == c)
        pts_c = set(zip(cy_.tolist(), cx_.tolist()))
        deg = {p: sum((p[0] + a, p[1] + b) in pts_c for a, b in nb) for p in pts_c}
        ends = [p for p in pts_c if deg[p] == 1] or list(pts_c)
        start = min(ends, key=lambda p: (p[0], p[1]))  # top-most end first
        stack = [start]
        while stack:
            p = stack.pop()
            if seen[p]:
                continue
            seen[p] = True
            order.append(p)
            for a, b in sorted(nb, key=lambda d: -abs(d[0]) - abs(d[1])):
                q = (p[0] + a, p[1] + b)
                if q in pts_c and not seen[q]:
                    stack.append(q)
    if order:
        oy_, ox_ = np.array(order).T
        tk = np.ones(skel.shape)
        tvals = t0 + (1 - t0) * np.arange(len(order)) / max(1, len(order) - 1)
        tk[oy_, ox_] = tvals
        _, (iy, ix) = ndimage.distance_transform_edt(~skel, return_indices=True)
        by, bx = np.nonzero(body)
        t_map[by, bx] = tk[iy[by, bx], ix[by, bx]]
        pen.extend((x, y, tv) for (y, x), tv in list(zip(order, tvals))[::3])
    t_map[np.isnan(t_map) & mask] = 1.0
    ys, xs = ys_all, xs_all
    return ys, xs, np.zeros(len(xs), dtype=int), t_map[ys, xs], [np.array(pen, dtype=float)]


_BOOK_STROKES = None


def book_strokes(letter):
    """Stroke paths for a letter, in the book's writing order (scripts/stroke_paths.yaml)."""
    global _BOOK_STROKES
    if _BOOK_STROKES is None:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stroke_paths.yaml")
        _BOOK_STROKES = yaml.safe_load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    return _BOOK_STROKES.get(letter)


def write_plan(letter, strokes):
    """Glyph pixels with the stroke they belong to and their position (0..1) along it."""
    mask_img, mask, ox, oy, gw, gh = _letter_mask(letter, 640, 300)
    ys, xs, pix_step, pix_t, pens = _manual_order([{"path": p} for p in strokes], mask, ox, oy, gw, gh)
    return mask_img, ox, oy, gw, gh, ys, xs, pix_step, pix_t, pens


def write_slide_segments(slide, chapter, number, total, narrator, tmp, tag):
    """Write a letter stroke by stroke, in the order the Class 1 book teaches.
    Strokes come from the slide (`strokes`) or from scripts/stroke_paths.yaml."""
    letter = slide["write"]
    strokes = slide.get("strokes") or book_strokes(letter)
    if not strokes:
        raise SystemExit(f"No stroke order for {letter}: add it to scripts/stroke_order.yaml")
    img, d, theme = base_canvas(slide, chapter, number, total)
    if slide.get("heading"):
        centered(d, 160, slide["heading"], font(76), theme["text"])
    mask_img, ox, oy, gw, gh, ys, xs, pix_step, pix_t, pens = write_plan(letter, strokes)
    for yy in (oy, oy + gh * 0.37, oy + gh):
        d.line([(300, yy), (W - 300, yy)], fill="#D6CFC0", width=4)
    guide = Image.new("RGB", (W, H), "#E4DED0")
    img.paste(guide, (0, 0), mask_img.point(lambda v: 110 if v > 127 else 0))
    base = np.array(img)

    # timing: each stroke gets time in proportion to its length (at least 0.7 s), with a short
    # pen-lift between strokes; the whole drawing fills the narration, but never rushes.
    mp3, length = narrator.say(slide.get("write_narration", ""), slide, default_len=4)
    n = len(pens)
    lens = np.array([max(1.0, float(np.sum(np.hypot(*np.diff(p, axis=0).T)))) if len(p) > 1 else 1.0
                     for p in pens])
    gap = 0.35
    draw_time = max(length * 0.85, 1.1 * n + 1.5)
    dur = np.maximum(0.7, (draw_time - gap * (n - 1)) * lens / lens.sum())
    start = np.concatenate([[0.4], 0.4 + np.cumsum(dur + gap)[:-1]])
    pix_time = start[pix_step] + pix_t * dur[pix_step]
    total_t = max(length + float(slide.get("pause", 1.2)), float(start[-1] + dur[-1]) + 1.5)
    n_frames = int(total_t * FPS)
    order = np.argsort(pix_time)
    sy, sx, st = ys[order], xs[order], pix_time[order]

    ink = np.array(Image.new("RGB", (1, 1), theme["accent"]))[0, 0]
    badge_font = font(56)
    badges = []
    for i, p in enumerate(pens):
        lab = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lab)
        ld.ellipse([18, 18, 102, 102], fill=theme["band"])
        num = str(i + 1)
        ld.text((60 - ld.textlength(num, font=badge_font) / 2, 26), num, font=badge_font, fill="white")
        badges.append(np.array(lab))

    def frames():
        cur = base.copy()
        k = 0
        yy, xx = np.ogrid[-16:17, -16:17]
        dot = (xx * xx + yy * yy) <= 256
        for f in range(n_frames):
            t = f / FPS
            k2 = np.searchsorted(st, t, side="right")
            cur[sy[k:k2], sx[k:k2]] = ink
            k = k2
            frame = cur.copy()
            i = int(np.searchsorted(start, t, side="right")) - 1
            if 0 <= i < n and t <= start[i] + dur[i] + gap * 0.6:
                p = pens[i]
                frac = min(1.0, max(0.0, (t - start[i]) / dur[i]))
                bx, by = p[0]  # stroke number beside where the stroke starts
                bx, by = int(bx) - 60, int(by) - 60
                b = badges[i]
                h0, w0 = b.shape[:2]
                if 0 <= by and by + h0 <= H and 0 <= bx and bx + w0 <= W:
                    region = frame[by:by + h0, bx:bx + w0]
                    a = b[..., 3:4] / 255.0
                    region[:] = (region * (1 - a) + b[..., :3] * a).astype(np.uint8)
                if frac < 1.0:  # pencil tip
                    px, py = p[min(len(p) - 1, int(frac * (len(p) - 1)))]
                    px, py = int(px), int(py)
                    region = frame[py - 16:py + 17, px - 16:px + 17]
                    if region.shape[:2] == dot.shape:
                        region[dot] = (45, 45, 45)
            yield frame

    out = os.path.join(tmp, f"{tag}_w.mp4")
    frames_segment(frames(), n_frames, mp3, length, total_t - length, out)
    return [out]


# ------------------------------------------------------------------ build --

def build(chapter_file, no_audio=False):
    with open(chapter_file, encoding="utf-8") as f:
        chapter = yaml.safe_load(f)
    chapter["_dir"] = os.path.dirname(chapter_file)
    slug = os.path.basename(chapter["_dir"])
    slides = chapter["slides"]
    os.makedirs(OUT_DIR, exist_ok=True)
    print(f"Building {slug}: {len(slides)} slides")

    with tempfile.TemporaryDirectory() as tmp:
        narrator = Narrator(chapter, tmp, no_audio)
        parts = []
        for i, slide in enumerate(slides):
            tag = f"s{i:03d}"
            if slide.get("write"):
                if slide.get("narration"):
                    intro = dict(slide, text=None)
                    png = os.path.join(tmp, f"{tag}.png")
                    render_slide({**intro, "big": slide["write"]}, chapter, i, len(slides)).save(png)
                    mp3, length = narrator.say(slide["narration"], slide)
                    out = os.path.join(tmp, f"{tag}_intro.mp4")
                    still_segment(png, mp3, length, 0.5, out)
                    parts.append(out)
                parts += write_slide_segments(slide, chapter, i, len(slides), narrator, tmp, tag)
            else:
                png = os.path.join(tmp, f"{tag}.png")
                render_slide(slide, chapter, i, len(slides)).save(png)
                if i == 0:
                    Image.open(png).resize((1280, 720)).save(
                        os.path.join(OUT_DIR, f"{slug}-thumbnail.jpg"), quality=90)
                mp3, length = narrator.say(slide.get("narration"), slide)
                out = os.path.join(tmp, f"{tag}.mp4")
                still_segment(png, mp3, length, float(slide.get("pause", 1.0)), out,
                              zoom=bool(slide.get("image")) and chapter.get("zoom", True))
                parts.append(out)
            print(f"  slide {i + 1}/{len(slides)} done")

        listing = os.path.join(tmp, "list.txt")
        with open(listing, "w") as f:
            f.writelines(f"file '{p}'\n" for p in parts)
        out = os.path.join(OUT_DIR, f"{slug}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", listing, "-c", "copy", "-movflags", "+faststart", out], check=True)
        speed = float(chapter.get("speed", 1.0))
        if abs(speed - 1.0) > 1e-3:  # e.g. speed: 1.1 — the whole lesson, voice and slides, a bit faster
            fast = out[:-4] + "_fast.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-filter_complex",
                            f"[0:v]setpts=PTS/{speed}[v];[0:a]atempo={speed}[a]", "-map", "[v]", "-map", "[a]",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", str(FPS),
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
                            fast], check=True)
            os.replace(fast, out)

    with open(os.path.join(OUT_DIR, f"{slug}-description.txt"), "w", encoding="utf-8") as f:
        f.write(chapter.get("youtube_title", chapter.get("title", slug)) + "\n\n")
        f.write(chapter.get("youtube_description", "").strip() + "\n")
    print(f"Done: {out} ({duration(out):.1f}s)")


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
