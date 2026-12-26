#!/usr/bin/env python3
"""DIY perfume recipe inspired by Black Opium notes.

This is an original home-blending interpretation of publicly described
notes only. It is not the proprietary Black Opium formula.
"""

RECIPE = """DIY Inspired-by Black Opium (original, not proprietary formula), 30 g
Ingredients (g): perfumer's alcohol 24.00; black coffee 1.20; vanilla
1.50; jasmine 0.60; orange blossom 0.45; pear accord 0.60; pink pepper
0.15; patchouli 0.60; cedar 0.90.
Balance: coffee, patchouli and cedar give dark bitterness; vanilla, the
largest sweet note, rounds coffee without syrup. Pear lifts the start,
jasmine/orange blossom keep it floral, pink pepper adds sparkle.
Mixing: 1) Weigh patchouli, cedar, vanilla, coffee in glass; stir.
2) Add jasmine, orange blossom, pear; stir 1 min. 3) Add pink pepper,
then alcohol slowly; stir 2 min. 4) Rest 24 h, filter if cloudy, bottle
in dark glass.
Maceration: seal cool/dark 2-3 weeks, shake often. Coffee and
vanilla deepen after week 2; judge sweetness then, adjust vanilla
by 0.10 g if needed.
Safety: patch-test inner elbow 24 h; avoid broken skin, eyes, flames;
stop if irritated; follow supplier/IFRA limits.
"""


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    except OSError:
        # Never write beside this script; /output is the only destination.
        pass


if __name__ == "__main__":
    main()
