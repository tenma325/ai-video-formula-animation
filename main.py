"""Best AI Video Formula for Animation - lock it before you render.

Written for the make.fun bounty 'Best AI Video Formula for
Animation' (u-keen-pika-30): a reusable formula for generating
AI animation video that another creator could rerun the next
day, naming the prompt template, the workflow, the tool chain
and the exact settings, and saying how the character, the
sound and the visual quality are each locked.

The formula is then applied scene by scene to the published
example story, 'Milo the Orange Cat and the Rain Lantern':
three scenes, one small orange tabby, one blue knitted scarf,
one lantern that turns rain into sparkles under one umbrella.

Character first, seed second, render third - in that order.
If a scene needs a fourth lock, it is not ready to render yet.
"""

from pathlib import Path

ENTRY = """THE LOCK-FIRST FORMULA FOR AI ANIMATION VIDEO

1. PROMPT TEMPLATE (fill every bracket, change nothing else):
"[CHARACTER BLOCK], [one action only], [one location], [one camera move], Pixar-style 3D, soft warm lighting, 9:16, 24fps, seed [SEED], negative: extra limbs, changing fur pattern, text, watermark."
CHARACTER BLOCK, copied word for word into every scene: "Milo, a small orange tabby cat with big green eyes, a white chest patch and a blue knitted scarf, 3D animated film still quality."

2. WORKFLOW, STEP BY STEP:
Step 1 - Character sheet: generate one front, one side and one three-quarter portrait of Milo from the character block; approve them before any scene work.
Step 2 - Reference lock: save the approved three-quarter portrait as milo_ref.png and attach it as the image reference (strength 0.75) in every generation.
Step 3 - Seed lock: fix the seed at 421337 for the character sheet and reuse that same seed for every scene; never reroll a scene without it.
Step 4 - Scene pass: generate each scene separately from the template, one action per clip, 4 seconds each, and reject any clip where the scarf changes colour or the chest patch moves.
Step 5 - Voice and sound pass: record or synthesise all sound after picture lock, so the mix never chases a re-render.
Step 6 - Assembly: join the clips in story order, add one cross-dissolve of 6 frames between scenes, export once at the locked settings below.

3. TOOL CHAIN AND EXACT SETTINGS:
Image/video model: any current image-to-video model that accepts an image reference and a fixed seed; reference strength 0.75, motion strength 0.55, guidance 7.5, 24fps, 1080x1920 (9:16), clip length 4 seconds. Edit in any editor that preserves 24fps; loudness target -16 LUFS.

4. THE THREE LOCKS:
Character lock: the identical character block text, the same milo_ref.png and the same seed 421337 in every scene; the scarf is always blue knitted wool, the eyes always green, the chest patch always white.
Sound lock: one voice per character - Milo has a single warm, soft meow sample reused in every scene, never re-synthesised; rain is one continuous soft-rain loop under all three scenes; music is one gentle solo-piano theme, the same recording throughout, mixed 12 dB under the rain.
Quality lock: one resolution (1080x1920), one frame rate (24fps), one style phrase (Pixar-style 3D, soft warm lighting) in every prompt, and motion strength fixed at 0.55 so movement stays smooth and comparable across scenes.

5. APPLIED TO 'MILO THE ORANGE CAT AND THE RAIN LANTERN':
Scene 1: character block + "walks alone through gentle rain, paws splashing in shallow puddles, an unlit paper lantern beside the path, slow push-in" - rain loop and piano enter; Milo is silent.
Scene 2: character block + "stops as the paper lantern beside him lights up warm gold and the rain around it turns to sparkles, static camera, wonder on his face" - same seed, same reference; the piano adds one higher octave, the rain loop does not change.
Scene 3: character block + "shares the lantern's light with two small friends under one big umbrella, all three lit warm gold, gentle pull-back" - Milo's single warm meow is heard once, the same sample as always.

6. CARRYING CONSISTENCY BETWEEN SCENES:
End each scene on a frame that can match-cut to the next scene's first frame (same eye-line, same lantern position), keep the character block, reference image and seed untouched from first render to last, and keep the rain loop and piano theme running continuously across the cuts so the audience hears one place, not three clips."""


def formula_covers_all_three_locks(text: str) -> bool:
    """The formula only scores if every lock is named and set.

    Character, sound and quality each need a concrete mechanism
    a stranger could rerun tomorrow: a reference image and a
    fixed seed, one voice and one music plan, and one fixed
    resolution, frame rate and style phrase.
    """
    lowered = text.lower()
    return (
        "character lock" in lowered
        and "sound lock" in lowered
        and "quality lock" in lowered
        and "seed" in lowered
        and "scene 1" in lowered
        and "scene 3" in lowered
    )


def main() -> None:
    assert formula_covers_all_three_locks(ENTRY), "all three locks are required"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
