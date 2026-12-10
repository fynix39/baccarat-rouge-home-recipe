"""Baccarat Rouge 540-inspired home recipe entry.

The blend is modelled as measured ingredients in millilitres so the
arithmetic can be checked before the recipe text is emitted: the
concentrate parts must sum to 5.4 mL, and with 24.6 mL of perfumer's
alcohol the bottle is 30 mL at about 18% strength. The emitted text
must fit the contest gate of 1-1000 characters in /output/entry.txt.
"""

from dataclasses import dataclass
from pathlib import Path

GATE_MAX_CHARS = 1000
ALCOHOL_ML = 24.6
BOTTLE_ML = 30.0


@dataclass(frozen=True)
class Ingredient:
    name: str
    millilitres: float
    role: str


INGREDIENTS = (
    Ingredient("ambroxan 10% in DPG", 2.0, "ambergris-like drydown"),
    Ingredient("amberwood accord", 1.2, "woody amber heart"),
    Ingredient("hedione", 0.8, "jasmine air"),
    Ingredient("ethyl maltol 10%", 0.4, "sugar-cane sweetness"),
    Ingredient("saffron tincture 10%", 0.3, "spiced top"),
    Ingredient("fir balsam absolute 10%", 0.3, "resinous base"),
    Ingredient("cedarwood oil", 0.3, "dry wood base"),
    Ingredient("oakmoss absolute 10%", 0.1, "mossy depth"),
)

RECIPE = (
    "Baccarat Rouge 540-inspired home blend (30 mL, ~18%). "
    "Materials from perfumery suppliers, measured by pipette: "
    "ambroxan 10% in DPG 2.0 mL (ambergris-like drydown), "
    "amberwood accord 1.2 mL, hedione 0.8 mL for the jasmine air, "
    "ethyl maltol 10% 0.4 mL for sugar-cane sweetness, "
    "saffron tincture 10% 0.3 mL, fir balsam absolute 10% 0.3 mL, "
    "cedarwood oil 0.3 mL, oakmoss absolute 10% 0.1 mL. "
    "Concentrate is 5.4 mL: add the base materials first, then the "
    "amberwood and hedione heart, and the saffron last so its spice "
    "stays a top note; swirl one minute. Top with 24.6 mL perfumer's "
    "alcohol, cap and shake. Macerate 14 days in a dark, cool place, "
    "shaking daily for the first week; if the saffron still smells "
    "sharp or metallic, rest 7 more days until the amber turns smooth "
    "and sweet. Patch-test first, then spray once or twice on pulse "
    "points and do not rub. Store upright away from heat and light. "
    "An original inspired-by blend from the public notes, not the "
    "commercial formula."
)


def check_arithmetic() -> float:
    concentrate = round(sum(item.millilitres for item in INGREDIENTS), 4)
    if concentrate != 5.4:
        raise ValueError(f"concentrate sums to {concentrate} mL, not 5.4")
    if round(concentrate + ALCOHOL_ML, 4) != BOTTLE_ML:
        raise ValueError("concentrate plus alcohol is not a 30 mL bottle")
    return concentrate / BOTTLE_ML


def main() -> None:
    strength = check_arithmetic()
    if not 0.17 < strength < 0.19:
        raise ValueError(f"strength {strength:.1%} is not about 18%")
    for item in INGREDIENTS:
        if item.name.split(" 10%")[0] not in RECIPE:
            raise ValueError(f"{item.name} is missing from the recipe text")
    if "14 days" not in RECIPE or "Patch-test" not in RECIPE:
        raise ValueError("maceration and patch-test steps must be stated")
    if not 1 <= len(RECIPE) <= GATE_MAX_CHARS:
        raise ValueError(f"recipe is {len(RECIPE)} chars, gate is 1000")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
