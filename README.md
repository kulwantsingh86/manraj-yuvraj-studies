# Manraj Yuvraj Studies

Simple Punjabi lessons for Class 1 kids, made as YouTube videos.

Each lesson is one folder in `chapters/`. It holds a `chapter.yaml` file with the slides and what the narrator says. When you push a change, GitHub Actions turns the lesson into a video with a female Punjabi voice-over (Vaani), a thumbnail and a YouTube description.

## How it works

```
chapters/
  01-painti-row-1/
    chapter.yaml      <- slides + narration (edit this)
    owl.png           <- optional pictures used on slides
scripts/build_video.py  <- turns chapter.yaml into a video
.github/workflows/build-videos.yml  <- runs the build on GitHub
```

1. Copy `chapters/00-sample-painti-row-1` and rename it, for example `01-painti-row-1`.
2. Edit `chapter.yaml`. Each slide can have:
   - `heading`: a line at the top
   - `big`: a large letter or word
   - `text`: a line under it
   - `image`: a picture file in the same folder
   - `narration`: what the voice says (the slide stays on screen for as long as the voice speaks)
   - `pause`: extra seconds of silence after the voice (default 1)
   - `theme`: `sunny`, `sky` or `leaf`

   At the top of the file, `voice` picks the narrator: `pa-IN-VaaniNeural` (female Punjabi, default) or `pa-IN-OjasNeural` (male). `voice_speed` sets the pace, for example `"-10%"` for a little slower.
   `speed: 1.1` plays the whole finished lesson (voice and slides) 1.1× faster. **Use `speed: 1.1` for every new subject** — it is our standard pace.
3. Commit and push. Then open the **Actions** tab, select the latest **Build lesson videos** run and download **lesson-videos**. It contains:
   - `<chapter>.mp4`: the video
   - `<chapter>-thumbnail.jpg`: the thumbnail
   - `<chapter>-description.txt`: the title and description for YouTube

You can also rebuild a single chapter: go to **Actions → Build lesson videos → Run workflow** and enter the chapter folder name.

## Build on your own computer (optional)

You need Python 3, ffmpeg and the Noto Sans Gurmukhi font (put `NotoSansGurmukhi-Bold.ttf` in a `fonts/` folder).

```
pip install -r requirements.txt
python scripts/build_video.py chapters/00-sample-painti-row-1/chapter.yaml
python scripts/build_video.py --all --no-audio    # quick silent test
```

## Note

This repository is public. Keep photos of the textbook in `book-photos/`, which is never uploaded. All lesson text, pictures and voice-overs here are our own.
