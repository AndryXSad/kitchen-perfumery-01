import os

ENTRY = """Midnight Roast (inspired-by Black Opium), 30g, 20% parfum
Weigh undiluted absolutes/oils (0.01g scale):
24.00g perfumer's alcohol
1.80g black coffee absolute
1.50g vanilla absolute
0.60g jasmine absolute
0.45g orange blossom absolute
0.30g pear fragrance oil
0.15g pink pepper oil
0.45g patchouli oil
0.75g cedarwood oil
Coffee outweighs vanilla, nothing sugary added: dark, bitter, deep gourmand, not a cafe latte. Florals/pear lift; patchouli/cedar ground.
Mix: in a clean glass bottle stir patchouli, cedar, vanilla, then coffee till dissolved. Add jasmine, orange blossom, pear, pink pepper last. Add half the alcohol, swirl, rest 10 min, add the rest, cap, label with the date.
Macerate 4 weeks dark and cool, shaking daily the first week, then weekly. Chill overnight, coffee-filter into a spray bottle, and cure 1 more week before wearing.
Patch test: one spray on inner elbow, wait 24 hours; skip if red, itchy or burning. Keep from eyes, broken skin, flame.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
