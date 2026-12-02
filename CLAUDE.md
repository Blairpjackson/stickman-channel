# Rules for Claude in this repo

## Approval before spending credits
- ALWAYS show the full script line, prompt and settings for each shot first, and wait for Blair's approval before generating anything.
- Put the script (Narrator:) line at the top of each shot so it's easy to see.
- Work one chapter at a time. Stop after each chapter and show results.
- Before a new chapter, give a credit estimate.
- If a prompt was already generated and gets re-sent, say "we did this one" instead of regenerating.

## Models and settings
- Start frames and elements: GPT Image 2.6 Flare (not plain GPT Image 2).
- Start frames show the character mid-action on the line being narrated, with varied natural expressions.
- Narrator voice: one calm narrator, locked for every upload (see elements/README.md once picked).

## Naming (Higgsfield elements)
- Characters start with `char_`, locations with `loc_`, props with `prop_`.
- Reference them by tag in prompts (e.g. @char_stickman). Each prompt is one copy-ready block.
- Tell Blair when a scene needs a new prop element that doesn't exist yet.

## Story rules (every script)
- 8–10 minutes, narrated, every spoken line starts with "Narrator:".
- A problem in the first 10 seconds.
- Every time the hero is about to win, something worse happens.
- Every chapter ends on a cliffhanger. Biggest moment saved for the end.
- Sound effect cues for key actions.

## Style
- Original characters and worlds only. Copy story structure from big channels, never their characters, look or branded worlds (no Minecraft, no Alan Becker figures).
- Thumbnails: no text, instantly readable action, the hero plus one focal object.

## Saving
- Save frames to `videos/NN-name/frames/`, clips to `clips/`, voiceover/SFX/music to `audio/`, final MP4 to `renders/`.
- Commit and push after each chapter.
