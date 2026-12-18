---
name: tamil-english-captions
description: Transcribe Tamil or Tamil-English code-switched speech from uploaded video or audio, translate it into natural English, and generate verified speech-synced subtitles for Reels, Shorts, YouTube and other edits. Use when a creator requests Tamil translation, captions, SRT, subtitle timing, kinetic caption emphasis, or caption correction.
---

# Tamil → English captions

Keep the creator's original voice, meaning, hook and delivery. This is an agent workflow, not a trained speech recognition model.

## 1. Establish the timeline
- Inspect the actual source audio and video duration, stream offsets and frame rate. Use a supported audio/video understanding tool or a timestamped Tamil ASR engine; metadata or images alone cannot establish spoken words.
- Default to no cuts. If the creator says the clip is already edited or requests no cuts, preserve every frame. Otherwise follow their explicit editing instructions.
- Work in source-relative milliseconds (zero = first frame of the video). When extracting or chunking audio, account for stream and chunk offsets. For long clips use overlapping chunks and reconcile boundary duplicates.
- If audio access, Tamil ASR or necessary capabilities are missing, state the blocker and ask for audio or a transcript. Never invent speech or timing.

## 2. Transcribe first, translate second
- Listen to the full clip in order. Produce a verbatim Tamil transcript in Tamil script, preserving English technical terms, slang, repetition, negation, numerals and questions.
- Capture a timestamped phrase or clause for each spoken unit. Re-listen to proper nouns, unclear terms, numbers and the start/end of each phrase. Verify product spelling using the visible source or official materials where needed; do not turn external facts into new spoken content.
- Use context to distinguish actual editor directions from narration about editing. Record actionable spoken directions separately, with their source times; when ambiguous ask rather than silently cutting or changing the footage.
- Translate meaning into concise conversational English, not word-for-word Tanglish. Keep first-person voice, rhetorical questions, tone, qualifiers, and intent. Do not add product claims, exaggerate statements, or sanitize mistakes by changing meaning. Explicitly flag unresolved words as [unclear] in review notes; if essential, mark them in captions too.
- See [translation examples](translation.md) for synthetic examples.

## 3. Make readable, synchronized cues
- Use actual source phrase boundaries; split on syntactic pauses and meaning. Do not claim word-perfect English alignment when only phrase timestamps exist: languages reorder words.
- Aim for one or two lines, around 32–40 characters per line and 10–20 characters per second. Use roughly 0.7–4 seconds per cue where natural. These are readability targets, not reasons to mistime speech. Preserve complete thoughts; avoid orphaned words or splitting proper names.
- Use a UTF-8 cue manifest (see reference). Keep integer milliseconds, chronological non-overlapping positive intervals, and bounds within the video duration.
- If an edit changes the timeline, work from the final audio or use a documented source-to-output map. Re-transcribe a phrase crossing a removed section rather than repeating a whole sentence over a fragment. No cuts means unchanged timestamps.
- Generate plain English SRT with the helper: `python3 captions.py cues.json captions.en.srt`. Keep caption styling separate from SRT. For animation, choose 1–3 meaningful English words per cue and highlight them in orange/yellow or an explicitly requested palette. Synchronize emphasis to the spoken thought, not guessed phoneme timing. Keep text clear of faces and platform UI; preview at phone size.

## 4. Quality and delivery
- Compare every English cue against the actual Tamil audio; review the full output, especially the hook, cuts, numbers, brand names and negations. Fix sync drift, repeated cues, collisions and translation errors.
- Deliver English SRT, timestamped Tamil transcript, cue manifest, and optionally styled video/ASS when requested and supported. Report uncertain phrases and any unperformed audio or visual review honestly. Do not claim a render or listening pass that did not happen.
- Keep recordings, transcripts and credentials private; use authorized tools and avoid uploading media to unapproved external services. Do not publish personal clips or captions as examples.
