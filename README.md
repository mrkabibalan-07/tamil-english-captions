# Tamil → English Captions

**Create natural English subtitles from Tamil and Tanglish speech.**

An open-source agent skill for Tamil creators making Instagram Reels, YouTube Shorts and long-form videos. Built from a practical video-editing workflow by Mr_Kabibalan.

## What it does

- Transcribes original Tamil speech, including English technical terms.
- Translates meaning and tone into natural, readable English.
- Preserves the original hook and voice, and respects no-cut footage.
- Aligns subtitle cues to actual speech and exports English SRT.
- Guides keyword highlights and kinetic captions without changing meaning.
- Checks cue timing, overlaps, reading speed and video duration.

## Get started

Download or clone this repository and import the repository folder into an agent that supports Agent Skills, or supply its SKILL.md and resources as context to your assistant.

Upload a Tamil video and ask:

> Use the Tamil to English Captions skill. Listen to the entire clip, transcribe Tamil, translate to natural English, preserve my original footage, and deliver a speech-synced English SRT. Highlight key words in orange or yellow if rendering captions.

The agent needs access to the audio and a capable Tamil speech recognition or audio-understanding tool. This is a workflow skill, not a standalone ASR model; accuracy depends on the audio and tools available.

## Try the SRT exporter

Requires Python 3.8+; no external dependencies.

```bash
cd tamil-english-captions
python3 captions.py example.json example.en.srt
python3 -m unittest -v
```

Example (synthetic):

| Tamil | English |
| --- | --- |
| இதைப் பார்த்தீங்களா? | Have you seen this? |
| எல்லா model-மும் ஒரே மாதிரி இல்லை. | Not every model is the same. |

The exporter validates human/agent-reviewed cue manifests; it does not transcribe audio by itself. The examples contain no private recordings or personal transcripts.

## Contribute

Tamil dialect coverage, code-switching examples and caption-quality improvements are welcome. Use fictional or consented examples only.

**If you find this useful, give the repository a ⭐ and share it with another Tamil creator.**

MIT license.

