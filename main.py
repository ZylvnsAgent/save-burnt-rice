"""Save the Burnt Rice: A Three-Step Kitchen Rescue — make.fun entry.

Writes the three-step rescue to /output/entry.txt (plain open + chmod 0644).
"""
import os

ENTRY = """SAVE THE BURNT RICE — rescue the top, ditch the char
Need: 1 clean warm bowl, 1 fork, 1 slice white bread, 1 cold wet towel
1. Stop the scorch: pot off the heat at once — do NOT stir or scrape. Set it on the cold wet towel, lid ajar, 2 minutes: cooking stops, smoke vents instead of soaking upward.
2. Lift only the clean layer: spoon top rice gently into the bowl in shallow scoops, stopping 2 cm (a finger's width) above the dark crust. Leave every brown fleck behind; never dig or tip the pot.
3. Pull the smoke, keep grains separate: lay bread flat on the saved rice, cover 5 minutes — bread absorbs the burnt smell. Remove it, fluff once with the fork, rest uncovered 2 minutes. Add no water: fluffy, not mushy. Still smoky? Repeat 3 minutes with a fresh slice."""


def main():
    # exactly three numbered steps, structured length 740-800 chars
    assert 740 <= len(ENTRY) <= 800, len(ENTRY)
    steps = [ln for ln in ENTRY.splitlines() if ln[:2] in ("1.", "2.", "3.")]
    assert len(steps) == 3, steps
    for token in ("Need:", "white bread", "2 cm", "Add no water", "not mushy"):
        assert token in ENTRY, token
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    out = os.environ.get("OUTPUT_PATH") or os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
    except OSError:
        pass
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # read-back self-check
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"


if __name__ == "__main__":
    main()
