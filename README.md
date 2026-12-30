# TrippyToon Animation

Code-drawn 2D cartoon Shorts in Python. Every frame is drawn and animated
in code (PyCairo), so a 25-40 second vertical cartoon can be rendered
without image or video generation credits.

Built for my own YouTube Shorts and used in real published videos.
Early and rough in places, but it works end to end: script in,
1080x1920 MP4 out, with word-synced captions.

## What's here

- `scripts/toon.py` - drawing and animation primitives
- `scripts/lazy.py` - the main character, drawn in code
- `scripts/cast.py` - supporting characters
- `scripts/timing.py` - scene and caption timing
- `scripts/align.py` - word alignment for captions (PocketSphinx)
- `scripts/soundkit.py` - sound effects helpers
- `examples/` - two complete episodes (job interview, you too)

## Requirements

- Python 3
- PyCairo (`pycairo`), NumPy, PocketSphinx
- ffmpeg on PATH

## Why

Small creators who want consistent animated characters usually have to
pay per generated clip, and the character changes between scenes.
Drawing the character once in code keeps him identical in every scene
and makes re-renders free.

## Status

Personal project, actively used and changed as I publish. Issues and
suggestions welcome.
