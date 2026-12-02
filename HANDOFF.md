# Handoff: start here in a new chat

**New chat (Claude app):** paste → *"Continue my stickman channel. Read CLAUDE.md and HANDOFF.md in my GitHub repo Blairpjackson/stickman-channel (branch `main`), then tell me where things stand and the next step. Show me every prompt before generating."*
**Claude Code:** open the repo; `CLAUDE.md` loads automatically.
Needs the **Higgsfield** and **GitHub** connectors on (vidIQ optional, ask before spending).

## Where we are (2026-12-01)
**Goal:** a faceless animated Shorts channel in the Ricks Clips "hidden reason why" formula, built by an overnight agent (one Short a night). Long-form stickman videos come later, once Shorts show which topics hit.

**Done**
- ✅ Studied the long-form stickman tutorial and Alan Becker (`research/reference-video-breakdown.md`, `research/alan-becker-patterns.md`).
- ✅ Wrote a long-form script (Mad Scientist's Lab), then **retired it**: the tutorial creator made that exact video. Kept as a format example in `longform/videos/01-mad-scientist-lab-RETIRED/`.
- ✅ Studied all 150 Ricks Clips Shorts + 23 scripts → the 7-beat formula (`research/ricks-clips-study.md`).
- ✅ Decided: **Shorts first** (≈45–130 credits each vs ≈410–825 for long-form), long-form parked.
- ✅ Quoted video models for 5-second clips (`research/model-cost-test.md`).
- ✅ Repo set up like Microsurvivors/Pixel Told Stories: skills, queue, agents, reports, tools.

**Waiting for Blair (in this order)**
1. **Pick the lane + recurring character** (Ricks has no recurring character; that's our edge). Claude pitches 3 combos.
2. **Pick the stickman's color + accessory** → make `char_` element.
3. **Model test** on one Short's clips: Wan 3.0 (720p, audio off) vs Grok Imagine 1.5 Lite vs MiniMax H3 (Blair's proven model). ~100–150 credits. Winner goes into `stick-pipeline`.
4. Channel name, handle, logo, banner (`channel/branding.md`).
5. Researcher writes the first 3 drafts → Blair approves → first build.
6. Set up the nightly scheduled task with `agents/NIGHTLY_PROMPT.md`.

## Higgsfield
Nothing made yet. Record project, folder, element and voice IDs in `channel/higgsfield-ids.md` as they're created.

## How the agent remembers
It remembers nothing. Every night it reads: `CLAUDE.md` → `HANDOFF.md` → `approved-queue.md` → skills. Before it finishes it updates this file, `PROGRESS.md`, the queue, and writes `reports/`.
