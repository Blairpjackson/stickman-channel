---
name: stick-style
description: The locked stickman-channel look for Shorts (simple cartoon stick figures, painted backgrounds, one recurring hero) and how to make every Higgsfield image and clip match it. Use whenever writing or checking an image or video prompt for this channel.
---

# Stickman channel: locked style

**Status: draft.** Lock this after the character element and the model test exist (see `HANDOFF.md`).

## The look
- Vertical **9:16**.
- **Simple cartoon stick figures**: round heads, clean thick outlines, simple expressive faces, one color per main character. Readable at phone size.
- **Detailed painted backgrounds** (bright, cinematic light) behind simple characters: the contrast is what makes the Ricks-style videos look rich.
- **Our own design**: never Alan Becker's color-coded figures, never Ricks Clips' characters, never a branded world (no Minecraft, no logos).
- **One recurring hero** `@char_stickman` (color + accessory TBD by Blair) appears in every Short as the narrator's stand-in, the clever one, or the doubter. This is our edge: Ricks has no recurring character.
- Characters **emote and gesture**; mouths may move while the narrator speaks their line.
- **No text, letters, numbers, signs with words, calendars or labels** inside generated images or clips (AI misspells them). Captions are added in assembly; thumbnails get text by script.
- No gore, no blood, no weapons aimed at people's faces (safety filter + young audience).

## Elements
| Tag | What | Status |
| --- | --- | --- |
| `@char_stickman` | the recurring hero | to make (Blair picks color + accessory) |
Add every new `char_` / `loc_` / `prop_` here and in `channel/higgsfield-ids.md`. Reuse before making new ones.

## Prompt templates
**Character element (gpt_image_2_6_flare, 9:16)**
```
Character reference sheet of an original cartoon stick figure: round white head, simple expressive face, thick clean dark outlines, [COLOR] stick body, wearing [ACCESSORY]. Front view, three-quarter view and side view, plus three expressions (smug, shocked, laughing), on a plain light gray background. Simple, readable at phone size, no text, no letters.
```
**Start frame (one per voice line)**
```
Use the reference images for the exact character designs. Vertical 9:16 cartoon frame: @char_stickman [action from the line, caught mid-word with a natural expression], [other characters], in [location] with a detailed painted background, [named light: lantern, sunset, storm light]. Simple stick figure characters with thick clean outlines against a rich painted scene. No text, no letters, no signs with words, no logos.
```
**Clip** (settings per `stick-pipeline`)
```
2D cartoon animation exactly matching the start frame's style and characters, motion from the very first frame. SHOT 1 (0.0-2.5s): ... SHOT 2 (2.5-5.0s): ... [Characters gesture and react; the character speaking may move its mouth.] No text, no letters, no new characters.
```

## Image check (before animating)
Right character design and color? Nothing from the wrong era? No text or fake letters? Extra limbs or merged characters? Fix once with an edit prompt: "Edit this image. Keep everything exactly the same. Change only: …"
