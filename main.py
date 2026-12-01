#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe for one single pack
to /output/entry.txt. No network, no absolute system paths.
"""

import os

ENTRY = """MISO-BUTTER CHICKEN RAMEN - one pack, upgraded.
Broth: 400ml water + flavour sachet + 1 tsp white miso + 1 tsp soy sauce + 1 tsp rice vinegar + 1/2 tsp sesame oil + pinch of sugar.
Protein: 80g sliced chicken thigh. Veg: 60g shredded cabbage, 40g sliced mushrooms. Egg: 1. Toppings: 1 spring onion, sliced; 1 tsp sesame seeds; 1 tsp butter; chilli flakes.
1. Boil the water on high; whisk in sachet, miso, soy, vinegar, sesame oil, sugar. 2. Add chicken and mushrooms; simmer on medium 3 min. 3. Add noodles and cabbage; cook 2 min, stir once. 4. Crack the egg in the centre, lid on, medium-low 2 min until the white sets. 5. Serve at once; top with spring onion, sesame, butter, chilli.
Variations: (a) Swap chicken for 80g firm tofu + 1 tsp peanut butter whisked into the broth. (b) Swap miso for 1 tbsp gochujang + a lime squeeze - spicy-sour.
Tips: (1) Keep 400ml water - more thins the broth. (2) Eat within 5 min; noodles keep drinking broth. (3) Taste first - the sachet is already salty."""

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    text = ENTRY.strip()
    chars = len(text)
    if not 1 <= chars <= 1000:
        raise SystemExit(f"entry must be 1-1000 chars, got {chars}")
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT_PATH}: {chars} chars")


if __name__ == "__main__":
    main()
