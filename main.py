#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe (1-1000 UTF-8 chars)
to /output/entry.txt. No arguments, no input, no network.
"""

import os

RECIPE = """SESAME-GINGER CRUNCH BOWL - one pack instant noodles.

BROTH: 1 tsp sesame oil, 1 tsp ginger, 1 garlic clove, 1 tsp soy sauce, 1 tsp vinegar, 1 tsp chilli crisp, 1 tsp peanut butter.
PROTEIN: 60 g shredded chicken. VEG: 1 spring onion, 40 g spinach, 50 g mushrooms. EGG: 1 egg, 6.5 min. TOPPINGS: 1 tsp sesame seeds, 1 tbsp peanuts, 1 lime wedge.

METHOD: 1) Boil 500 ml water; cook egg 6.5 min, cool, peel. 2) Cook noodles 2 min on med-high; stir in sachet, ginger, garlic, soy, vinegar, peanut butter; simmer 1 min. 3) Add mushrooms, spinach; cook 1 min. 4) Serve; top with chicken, egg, onion, sesame, peanuts, chilli crisp, sesame oil, lime.

VARIATIONS: 1) Spicy tuna: use 1 small tin tuna in chilli oil, skip peanut butter. 2) Veggie: 80 g fried tofu for chicken, 1 tsp miso in broth.

TIPS: 1) Cook noodles 30 sec short of packet time so they stay springy. 2) Add vinegar and lime last; early acid dulls broth. 3) Keep peanuts dry till serving so crunch survives."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
