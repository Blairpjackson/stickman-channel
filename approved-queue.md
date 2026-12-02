# Approved queue

The overnight agent builds **only** videos whose status is `approved`.

## How it works
1. The Researcher drafts a video here with status `draft` (topic, sources, script lines, shot prompts, thumbnail, title).
2. Blair reads it, changes anything, then sets the status to `approved` (or tells Claude "approve NNN").
3. At night the Builder builds every `approved` video exactly as written, then sets it to `built` (or `failed: reason`).
4. In the morning Blair reviews. Good → `posted` once it's up. Bad → back to `draft` with a note.

Statuses: `draft` → `approved` → `built` / `failed` → `posted`

## Rules for the agent
- Never change the meaning of an approved line. Reword only to fix timing or pronunciation, and log the change in the video's `script.md`.
- No sources listed = don't build.
- Follow `.claude/skills/stick-pipeline`, `stick-style` and `stick-script`.

---

(No videos yet. Blocked on: lane + recurring character, stickman design, model test. See `HANDOFF.md`.)

---

## Template (copy for each new video)

## NNN · [Short topic]
- **Status:** draft
- **Lane:** 
- **Title:** 
- **Thumbnail text:** (2–3 words, adds to the title, never repeats it)
- **Sources (2 opened, trustworthy):**
  1. 
  2. 
- **Watch out:** (what's legend, disputed, or invented for the story)
- **Story vs fact:** what's real (the mechanism) and what's dramatized (characters, dialogue)

### Elements
- Reuse: @char_… · New (flag to Blair): @loc_… / @prop_…

### Script (≈220 words, ≈60s; 7 beats; each line ≈2–4 sentences)
| # | Beat | Voice line |
|---|---|---|
| 1 | Hook: strange action | **…** |
| 2 | "You see," setup | **…** |
| 3 | Doubter's funny line | **…** |
| 4 | Escalation with exact numbers | **…** |
| 5 | Looks wrong | **…** |
| 6 | Twist | **…** |
| 7 | "You see," real reason + everyday comparison (ends on the payoff / loop lead-in) | **…** |

### Shots (one clip per line, see stick-pipeline)
| # | Start frame prompt (gpt_image_2_6_flare, 9:16) | Clip prompt (model per stick-pipeline) |
|---|---|---|
| 1 | `…` | `…` |

### Thumbnail
- Plan: promise · payoff (don't spoil) · feeling
- Background prompt: `…`
- Text: 

### Scorecard (Researcher self-check, 1–5)
Hook · Doubter · Twist · Truth · Visual · Timing

### Cost estimate
### Notes from Blair
