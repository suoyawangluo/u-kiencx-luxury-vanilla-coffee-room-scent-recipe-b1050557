import os

ENTRY = """Velvet Vanilla-Coffee Room Scent
600ml water
1 tbsp coffee beans, coarsely cracked (not ground)
1 vanilla pod, split, or 2 tsp vanilla extract
1 tsp cacao powder, 1 tbsp brown sugar
2 wide strips orange peel, 1 small cinnamon stick, pinch of salt

1. Add everything except vanilla to a small pan; bring just to a simmer, never a rolling boil.
2. Lowest heat, lid ajar, 25 minutes. Top up with 100ml hot water if it drops by a third.
3. Off heat, stir in vanilla, rest 5 minutes, then leave uncovered in the room. Rewarm once next day.

Scent: warm vanilla first, soft roasted coffee beneath, a whisper of orange and cocoa — like a quiet hotel lobby. Room scent only; never apply to skin, never let the pan boil dry.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
