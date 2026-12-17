import os

RECIPE = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold milk, 10g honey, 120g ice.
1. Sift matcha into a bowl, add 60g water at 75C.
2. Whisk fast in a W motion for 20 seconds until frothy, with no clumps.
3. Stir in the honey while warm until dissolved.
4. Fill a glass with ice, pour in the milk, then slowly pour the matcha over the top so it layers. Stir before drinking.
Tip: 75C, never boiling, keeps it sweet; 1:15 matcha-to-water stays bold under milk.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
