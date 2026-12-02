# Claude: read this first

This repo is Blair's **stickman channel**: faceless animated YouTube Shorts (main format) in the proven "hidden reason why" story formula, made with Claude + Higgsfield. Long-form stickman videos (8–10 min) are **parked** in `longform/` for later.

**At the start of every session:** read `HANDOFF.md` (where we are + next step), then `PROGRESS.md`. Before working on a video, read the skills in `.claude/skills/stick-*` and the video's folder. Then tell Blair in 2–3 lines where things stand and what the next step is, and wait.

## Rules (Blair's preferences, always follow)
1. **Show the script line, full prompt and settings for every shot BEFORE generating anything. Wait for approval.** Put the script line highlighted at the top of each shot. (The night agent builds only `approved` queue entries; that is Blair's approval.)
2. **One image per prompt.** No duplicate variations unless Blair asks.
3. **One step at a time** in chat. Finish a step, show it, ask before moving on.
4. Images: **GPT Image 2.6 Flare** (`gpt_image_2_6_flare`). Higgsfield only.
5. Element names: `char_` characters, `loc_` locations, `prop_` props. Reference them in prompts as `@name`, and in tool calls as `<<<element_id>>>`. Tell Blair when a new element is needed.
6. Each prompt is one copy-ready block.
7. **Facts:** every "you see, in real life…" payoff must be true, with **2 opened sources** listed in the queue entry. Legends and disputed claims are worded as such or dropped.
8. **Copy the format, never the content.** We model Ricks Clips' structure (`research/ricks-clips-study.md`). Never reuse their scripts, topics word for word, or art.
9. Credits are limited: quote the cost before generating, use the cheapest setup that works (`stick-pipeline`).
10. **vidIQ costs money:** never spend credits without Blair's OK, never at night.
11. **Never post** anything. Blair says "post it".
12. Blair is learning marketing strategy: explain *why* you recommend something, and challenge weak assumptions.
13. Save as you go: scripts, prompts, settings, job IDs and element IDs go in the repo. Commit and push after each step. Big media stays in Higgsfield, not the repo.
14. Update `HANDOFF.md` and `PROGRESS.md` at the end of each session.

## Skills in this repo (`.claude/skills/`)
- `stick-script`: topic test, fact rule, the 7-beat formula, timing, publish copy
- `stick-style`: the locked look, character rules, prompt templates
- `stick-pipeline`: build steps, models, settings, costs, assembly, saving

Account skills to use too: `script-guard` before generating, `thumbnail-maker` for thumbnails.

## Key IDs
See `channel/higgsfield-ids.md` (nothing made yet).

## Map
| Path | What it is |
| --- | --- |
| `HANDOFF.md` / `PROGRESS.md` | Where we are / dated log |
| `approved-queue.md` | Drafts → approved → built → posted |
| `agents/` | Researcher, Builder and the nightly scheduled-task prompt |
| `channel/` | Branding, Higgsfield IDs |
| `research/` | Ricks Clips study (format source), model cost test, reference video + Alan Becker notes |
| `ideas/` | Shorts ideas, parked long-form ideas |
| `videos/NNN-name/` | One folder per Short |
| `longform/` | Parked long-form workflow, prompts, elements, retired video 01 |
| `reports/` | Nightly build/research reports |
| `tools/` | `tighten_pauses.py`, `assemble.py`, `add_thumbnail_text.py` (run in the Higgsfield sandbox) |
