---
name: stick-pipeline
description: Build an approved stickman-channel Short end to end in Higgsfield: elements, voice lines first, pause tightening, one start frame + one clip per line, assembly in the Higgsfield sandbox, contact sheet, thumbnail, saving to Higgsfield and the repo. Use when making (or the overnight Builder is building) a video for this channel.
---

# Stickman channel: build pipeline

Only build a video whose script and prompts are **approved** (in chat, or `Status: approved` in `approved-queue.md`). Use `stick-style` for every prompt and `stick-script` for the words. Modeled on Blair's proven Microsurvivors pipeline (`micro-pipeline`).

## Open decisions (fill in, then delete this box)
- **Clip model:** pending the test (see `research/model-cost-test.md`). Until then use **`minimax_h3`** (proven on Blair's other channels: 2 credits/sec, 2K, image_references only).
- **Voice:** pending (Blair lets the AI pick; then it's locked). Record the voice ID and its **measured words per second** here.
- **Higgsfield project / folder IDs:** `channel/higgsfield-ids.md`.

## Steps and costs (target ≤ 150 credits per video, hard cap 250)
| # | Step | Tool / model | Settings | Credits |
|---|---|---|---|---|
| 0 | Check balance; quote the total | `balance` | stop if below budget | 0 |
| 1 | Folder `NNN-short-name` in the project | `create_folder` | | 0 |
| 2 | New elements only (check the table first) | `gpt_image_2_6_flare` → `elements_create` | 9:16 | 0.75 each |
| 3 | **Voice lines first**, one per beat | `text2speech_v2` elevenlabs, locked voice | hard words typed as they sound | ≈0.45 each |
| 3b | Check every line with faster-whisper vs the script; wrong word → redo once | sandbox | | ≈0.45 per redo |
| 4 | Tighten pauses + measure each line | `tools/tighten_pauses.py` | max pause 0.25s (hook 0.45s) | 0 |
| 5 | One **start frame** per line | `gpt_image_2_6_flare` | 9:16, refs = elements | 0.75 each |
| 5b | Image check (stick-style) | | fix once | 0.75 |
| 6 | One clip per line, all in one `generate_video_batch` | clip model (see above) | duration = tightened line + 0.5s, rounded **up** | model rate |
| 6b | Review every clip (1 frame/s strip) | sandbox | | 0 |
| 7 | Assemble | `tools/assemble.py` in the Higgsfield sandbox | `--loop` if the last line is a lead-in | 0 |
| 8 | Captions (big word-by-word, center) | sandbox (faster-whisper word times + ffmpeg) | | 0 |
| 9 | Check + contact sheet | ffprobe / ffmpeg | 55–62s, 1080×1920, no black frames | 0 |
| 10 | Thumbnail: background (no text) + text by script | `gpt_image_2_6_flare` + `tools/add_thumbnail_text.py` | | 0.75 |
| 11 | Save + log | `attach_project_asset`, git | | 0 |

**Rough cost per Short (7 lines ≈ 60s):** images ≈ 7 · voice ≈ 3 · thumbnail ≈ 1 · clips: MiniMax H3 ≈ 120 · Wan 3.0 720p ≈ 90 · Grok Lite ≈ 60 · Wan 3.0 480p ≈ 45 (5s-clip quotes × 12; check with `estimate_video_cost` before every batch).

## Exact calls (from Microsurvivors; adjust the clip call to the winning model)
- **Image:** `{"model":"gpt_image_2_6_flare","aspect_ratio":"9:16","folder_id":"<video folder>","use_unlim":false,"medias":[{"value":"<ref job id>","role":"image_references"}],"prompt":"..."}`
- **Element:** `{"category":"character"|"environment"|"prop","display_name":"...","name":"char_x","medias":[{"id":"<image job id>","type":"image_job"}]}`
- **Voice:** `{"model":"text2speech_v2","variant":"elevenlabs","voice_type":"preset","voice_id":"<locked voice>","folder_id":"...","use_unlim":false,"prompt":"<line>"}`
- **Clip, MiniMax H3:** `{"model":"minimax_h3","duration":<4-15>,"resolution":"2K","aspect_ratio":"9:16","folder_id":"...","use_unlim":false,"medias":[{"value":"<start frame job id>","role":"image_references"}, …],"prompt":"..."}` (refuses `start_image` together with references: pass every image as `image_references`).
- **Clip, Wan 3.0:** `{"model":"wan3_0","duration":<2-30>,"resolution":"720p","generate_audio":false,"aspect_ratio":"9:16","medias":[{"value":"<start frame job id>","role":"start_image"}],"prompt":"..."}` (start_image can't be combined with reference media).
- **Clip, Grok Lite:** `grok_video_v15_lite` with the start frame (check `models_explore` get for its exact roles first).
- **Wait** with `jobs_wait` (15s max per call).

## Where files are processed: the Higgsfield sandbox
Same as Microsurvivors: put the tools in the sandbox (`cat > x.py <<'EOF' … EOF` from `tools/`), `curl` the results down, run `tighten_pauses.py` → `assemble.py` → contact sheet, upload with `media_upload` + `curl -X PUT` + `media_confirm`, attach to the video folder. Run long renders with `background:true` and poll.

## Gotchas (inherited, verify on this channel)
- Say "motion from the very first frame" or the first second is still.
- Never speed up the voice. Rewrite the line instead.
- Failed generations are refunded: retry up to 5 times (simplify the wording, then one continuous shot). Safety-filter block twice → stop that video and report.
- Never ask for anything with writing on it.

## Save
- Attach every job to the video's Higgsfield folder.
- Repo `videos/NNN-name/`: `README.md` (folder ID, status, credits), `script.md` (lines, voice job IDs, raw/tightened lengths, any rewording), `shots.md` (prompts, refs, job IDs, notes), `publish.md` (title, description, thumbnail plan + job ID), `contact_sheet.jpg`. Big media stays in Higgsfield.
- Update `approved-queue.md`, `videos/LINEUP.md`, commit, push.
