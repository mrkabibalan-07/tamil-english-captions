# Tamil and Tanglish translation examples

All examples below are fictional practice phrases, not transcripts from a creator.

| Tamil or mixed speech | Natural English caption |
|---|---|
| இதைப் பார்த்தீங்களா? | Have you seen this? |
| இந்த feature ரொம்ப useful-ஆ இருக்கு. | This feature is really useful. |
| எல்லா model-மும் ஒரே மாதிரி இல்லை. | Not every model is the same. |
| நான் இன்னும் இதை try பண்ணல. | I haven't tried this yet. |
| இலவசம்னு சொல்றாங்க; ஆனா limit இருக்கு. | They say it's free, but there's a limit. |
| இந்த comment-ஐ burn பண்ணா hook நல்லா இருக்கும். | Burning this comment would make a great hook. |
| இங்கே zoom பண்ணுங்க. | Zoom in here. |

The last line may be a direct editing instruction only when context supports that reading. The preceding line might be narration. Do not silently turn mentions of effects into actions. Preserve conditional language and negatives. Do not translate product identifiers like Claude Code or NVIDIA into literal Tamil or substitute a different product.

## Cue manifest

Use integer source-relative milliseconds, with `duration_ms` equal to the current caption timeline duration. Include `ta` (verbatim Tamil/code-switched transcript), `en` (English caption), optional `emphasis` (English terms present in the caption), and optional review notes. The helper exports English only and checks structural timing; it does not recognize or translate speech.

See `example.json` for a synthetic two-cue file.
