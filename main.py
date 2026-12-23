#!/usr/bin/env python3
"""Kitchen-Table Santal 33: a beginner perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt,
where the make.fun grader reads it. Deterministic: no input, no network.
"""

from pathlib import Path

INGREDIENTS_G = {
    "perfumer's alcohol": 78.0,
    "sandalwood": 8.0,
    "cedar": 4.0,
    "iris": 2.5,
    "papyrus": 2.0,
    "violet": 1.5,
    "leather": 1.5,
    "cardamom": 1.0,
    "ambrox": 1.0,
    "musk": 0.5,
}

RECIPE = """Kitchen-Table Santal 33 - 100 g beginner batch
Use cosmetic-grade pre-diluted accords/oils; obey each supplier's skin-use limit.
Perfumer's alcohol 78g; sandalwood accord 8g; cedarwood oil 4g; iris (orris) accord 2.5g; papyrus accord 2g; violet leaf accord 1.5g; leather accord 1.5g; cardamom accord 1g; ambrox accord 1g; musk accord 0.5g. Total 100g.
Why: sandalwood leads the creamy woody base; cedar/papyrus keep it dry; iris/violet add powdery green lift; cardamom opens spicy; leather/ambrox give worn-in radiant depth; musk softens edges.
Method: 1) Tare a clean glass bottle on a 0.1g scale. 2) Weigh in accords/oils, swirl 1 minute. 3) Add alcohol slowly, cap, shake gently 30 seconds. 4) Macerate cool and dark 14 days, swirling on days 2, 7, 14; rest 48 hours, filter only if cloudy.
Safety: flammable; keep from flames/eyes, never ingest. Patch-test first: dab a drop inside your elbow, wait 24 hours; if red, itchy or burning, wash off, stop, and do not use it more widely."""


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
