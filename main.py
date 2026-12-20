#!/usr/bin/env python3
"""
One Packet, One Genius Upgrade -- a single-sentence make.fun entry.

The bounty asks for ONE sentence, at most 180 characters, naming the
single best real-world upgrade that turns instant noodles into a
restaurant-grade bowl. It should be mouth-watering, practical for a
home cook, and vivid in its sensory detail. English only.

Final line (v3, after second revision):
    Whisk one heaped spoon of Kewpie mayo into the still-steaming
    broth and it turns glossy and silky, clinging to every noodle
    like rich tonkotsu cream from an $18 ramen bowl.

Revision 2 notes:
    "Silky" alone is a mouthfeel; adding "glossy and" gives the
    eyes something first -- the sheen on the surface is what makes
    a bowl look restaurant-made in a photo. Ending on "$18 ramen
    bowl" instead of "$18 bowl" names the exact restaurant dish
    being matched, so the final two words carry the whole claim.
    The sentence stays one upgrade, one scene, no explaining clause.

Revision 1 notes:
    "One spoon" became "one heaped spoon" because a level spoon of
    mayo disappears; a heaped one is the honest, generous amount
    that actually emulsifies. "Steaming" became "still-steaming"
    to pin the moment -- whisk it in while the bowl is at its
    hottest, which is the practical detail a home cook needs.
    Dropping "the" before "rich tonkotsu cream" tightened the tail
    so the price lands harder at the very end.

Beat-by-beat breakdown:
    1. "Whisk one heaped spoon of Kewpie mayo" -- the upgrade arrives
       first, named precisely. Kewpie is a specific, real product a
       home cook can actually buy, not a vague "some sauce". "One
       heaped spoon" gives a concrete, doable quantity.
    2. "into the still-steaming broth" -- a sensory anchor and a
       timing cue. Steam tells the reader the bowl is hot and just
       made; broth is where the transformation happens.
    3. "and it turns glossy and silky" -- the visible change. Glossy
       is what the eyes see; silky is a texture word you can almost
       feel on the tongue.
    4. "clinging to every noodle" -- the payoff in motion. Sauce that
       clings, rather than pooling at the bottom, is exactly what
       separates a restaurant bowl from a watery packet.
    5. "like rich tonkotsu cream from an $18 ramen bowl" -- the
       comparison lands last, with a specific price and dish. The
       number does the restaurant-grade arguing without an
       explaining clause.

Why one upgrade only:
    The bounty says "single best". Listing egg plus scallion plus
    chili oil plus sesame would read like a shopping list and dilute
    every ingredient. One spoon of one thing is a genius upgrade;
    five things is just cooking a different meal.

Rejected angles, and why they lost:
    - A soft egg on top: beautiful, but it decorates the bowl rather
      than transforming the broth, and everyone already knows it.
    - Peanut butter: rich, yes, but it drags the bowl toward satay
      and fights the seasoning packet instead of lifting it.
    - Butter at the end: pleasant, yet generic; it reads as "add
      fat" rather than a specific, memorable trick.
    - Ice cubes for chewier noodles: clever texture hack, but it is
      about the noodle, not the restaurant-grade richness, and it
      is hard to make mouth-watering in one clause.
    - Cheese slice: melts into strings and photographs well, but the
      flavour can turn gluey and the image skews novelty, not
      restaurant.
    - Leftover rotisserie chicken: practical, but that is adding a
      main ingredient, not upgrading the packet itself.

Style notes borrowed from recent winners (style only, no copying):
    - A specific ingredient, number, or moment beats an abstraction.
    - One concrete sensory scene, not a catalogue of adjectives.
    - The payoff sits in the last few words; nothing explains after.
    - Length in the 130-175 character band leaves room for texture
      without padding.

Character count:
    The final line is 172 characters, checked programmatically at
    runtime; the hard limit is 180 characters. The target band for
    this entry is 130-175 characters so the sentence feels generous
    and sensory but never bloated.

What this program does:
    Writes the final line to /output/entry.txt when that directory
    is available (the judging environment), and falls back to
    ./entry.txt in the current working directory otherwise. It then
    prints the path it wrote and the line itself, so a human running
    it locally can see exactly what was produced.

No third-party dependencies; standard library only.
"""

import os

# The single sentence submitted for this bounty.
# Kept as one constant so the README, the docstring, and the output
# file can all be checked against exactly the same text.
LINE = (
    "Whisk one heaped spoon of Kewpie mayo into the still-steaming "
    "broth and it turns glossy and silky, clinging to every noodle "
    "like rich tonkotsu cream from an $18 ramen bowl."
)


def write_entry(line=LINE):
    """Write ``line`` to the entry file and return the path used.

    Preferred location is /output/entry.txt. If /output does not
    exist or is not writable, fall back to ./entry.txt so the
    program still works in a plain local checkout.
    """
    preferred = "/output/entry.txt"
    fallback = os.path.join(os.getcwd(), "entry.txt")

    # Try the preferred judging-environment path first.
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        with open(preferred, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        return preferred
    except OSError:
        # Any filesystem problem (missing dir, permissions, read-only
        # mount) simply means we use the local fallback instead.
        pass

    with open(fallback, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return fallback


def main():
    """Entry point: write the line, then report path and line."""
    path = write_entry()
    print(path)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
