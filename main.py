#!/usr/bin/env python3
"""Write the Smoky Wok Fried Rice recipe to /output/entry.txt.

Stdlib only. The recipe must be 1-1000 characters; the guard below
refuses to write anything outside that range.

Why this recipe: most fried rice entries pour soy sauce over the rice and
call it done. The upgrade here is a real street-stall move - the sauce is
poured onto the bare, smoking wok first, so it hisses, caramelises and
smokes before the rice ever touches it. That is where the wok hei comes
from, and it is something a beginner can actually do at home with one wok.
The butter at the end is the second lift: it rounds the salty, smoky sauce
into something rich instead of sharp. Everything else is discipline a
first-time cook can follow: cold day-old rice, one hot pan, and leaving the
rice alone long enough to char instead of steam.
"""

import os
import sys

RECIPE = """Smoky Wok Fried Rice

3 cups cold day-old jasmine rice, grains broken apart by hand.
Sauce: 2 tbsp light soy, 1 tbsp dark soy, 1 tbsp Shaoxing wine, 1 tsp fish sauce, 1 tsp sugar, 1/2 tsp white pepper.
150 g diced chicken thigh; 1 cup peas and carrots; 2 eggs, beaten; 4 garlic cloves, sliced; 1 tbsp grated ginger; 3 spring onions, sliced.
Heat the wok on high until it smokes, 2 minutes. Add 2 tbsp oil; fry garlic and ginger 20 seconds. Add chicken; fry 3 minutes. Push aside; scramble the eggs 1 minute into ribbons. Add the rice, spread flat, leave untouched 1 minute to char. Pour the sauce onto the bare hot wok - it hisses and caramelises - then toss hard 2 minutes. Add peas and carrots; cook 1 minute. Off the heat, toss in spring onions and a knob of butter.
Variations: prawns with chilli, or smoked tofu and mushrooms.
Tips: use cold day-old rice, never fresh. Let the rice sit so it chars instead of steaming. Never crowd the wok; cook in two batches if it steams."""

def main() -> int:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        print(f"recipe is {len(text)} chars, outside the 1-1000 gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
