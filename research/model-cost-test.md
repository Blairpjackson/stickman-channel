# Clip model cost test

## Quotes (Higgsfield `estimate_video_cost`, one 5-second clip, 2026-12-01)
| Model | Settings | Credits / 5s | ≈ per 60s Short (12 clips) | Notes |
|---|---|---|---|---|
| Wan 3.0 | 480p, audio off | 3.75 | ≈45 | cheapest; may look soft on big screens |
| Grok Imagine 1.5 Lite | default | 5 | ≈60 | fast first-frame animation |
| Wan 3.0 | 720p, audio off | 7.5 | ≈90 | start_image + end_image; no refs with start_image |
| Wan 2.7 | 720p | 7.5 | ≈90 | start_image |
| Kling 4.0 Flash | 720p | 7.5 | ≈90 | |
| MiniMax H3 | default | 10 | ≈120 | **proven** on Microsurvivors and Pixel Told Stories |
| Seedance 2.5 | 480p, audio off | 15 | ≈180 | too expensive for nightly |
| Wan 2.6 | 720p | 7.5 | — | skip: one loose reference image, no start frame |

## Plan (not run yet)
On one Short's lines (same start frames, same prompts): **Wan 3.0 720p** vs **Grok Lite** vs **MiniMax H3**, ≈100–150 credits total. Judge: character stays on-model, motion matches the prompt, no text/extra limbs, looks good at phone size. What matters is **credits per usable clip** (a cheap model that needs 2 tries costs as much as a pricier one that works first time).

## Result
(Write the winner here and in `stick-pipeline`.)
