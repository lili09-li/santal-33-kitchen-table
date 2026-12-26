#!/usr/bin/env python3
"""Kitchen-Table Santal 33: a beginner perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt,
where the make.fun grader reads it. Deterministic: no input, no network.
"""

from pathlib import Path

INGREDIENTS_G = {
    "perfumer's alcohol": 79.0,
    "sandalwood": 8.2,
    "cedar": 3.6,
    "iris": 2.3,
    "papyrus": 1.8,
    "violet": 1.0,
    "leather": 1.5,
    "cardamom": 0.8,
    "ambrox": 1.1,
    "musk": 0.7,
}

RECIPE = """Kitchen-Table Santal 33 - 100g beginner batch (unofficial homage)
Curve: bright cardamom/violet-leaf opening, powdery iris heart, creamy sandalwood-leather drydown warmed by ambrox, papyrus and cedar keeping it dry.
Use cosmetic-grade pre-diluted accords; obey supplier skin-use limits.
Perfumer's alcohol 79g; sandalwood accord 8.2g; cedarwood oil 3.6g; iris (orris) accord 2.3g; papyrus accord 1.8g; violet leaf accord 1g; leather accord 1.5g; cardamom accord 0.8g; ambrox accord 1.1g; musk accord 0.7g. Total 100g.
Sandalwood leads; musk softens edges without sweetening the woody core.
Method: tare glass bottle on 0.1g scale; weigh accords/oils, swirl 1min; add alcohol slowly, cap, shake gently 30s. Macerate sealed, dark, 18-22C for 14 days, gentle shake daily; rest 48h, filter only if cloudy.
Safety: flammable, keep from flames/eyes, never ingest. Patch-test inside elbow 24h; if red/itchy/burning, wash off and stop."""


def validate() -> None:
    """Guard the gate: 1-1000 characters, every note named, grams sum to 100."""
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, limit 1000")
    if abs(sum(INGREDIENTS_G.values()) - 100.0) > 1e-9:
        raise SystemExit("ingredient grams must sum to 100")
    lowered = RECIPE.lower()
    for note in INGREDIENTS_G:
        if note.split()[-1] not in lowered:
            raise SystemExit(f"recipe is missing {note}")
    if "patch-test" not in lowered:
        raise SystemExit("recipe is missing the patch-test warning")


def main() -> None:
    validate()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
