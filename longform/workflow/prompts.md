# Copy-ready prompts

## Research: what top videos share
```
Here's a screenshot of [CHANNEL]'s top videos sorted by Popular. Break down what these top performing videos have in common.
```

## Ideas
```
Give me a list of long-form video ideas built on what has already worked on this channel.
```

## Script prompt
```
Write an 8 to 10 minute narrated script. Start with a problem in the first ten seconds, end each chapter on a cliffhanger, save the biggest moment for the end and include sound effect cues for key actions. Label every spoken line "Narrator:".
```

## Production (Claude Code)
```
Read CLAUDE.md and longform/videos/[NN-name]/script.md. Check which elements the script needs and tell me any that don't exist yet. Then play me 3 calm narrator voices if none is locked yet.
Then do CHAPTER 1 ONLY: for each scene, show me the Narrator line, the start-frame prompt and the settings, and wait for my approval. After I approve, generate start frames with GPT Image 2.6 Flare using the locked elements, animate each into a ~5 sec clip, and generate the voiceover and SFX. Save everything into the video folder. Stop and show me before continuing.
```

## Continue
```
Looks good. Give me a credit estimate, then do the rest chapter by chapter.
```

## Assemble
```
Add subtle background music under the narration and assemble the full video.
```

## Fix a scene
```
Scene [N] feels weak. Redo it and rebuild the video.
```

## Packaging
```
Give me 10 title options built on the same pattern as the top videos in research/, and generate a thumbnail using the locked character and one focal object from the story. No text.
```
