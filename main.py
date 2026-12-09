import os
from pathlib import Path

ENTRY = "Madam Moiselle-inspired Eau de Parfum, 20% concentration in 80% perfumer's alcohol (190 proof / 95% ethanol).\n\nTop (30% of blend): sweet orange 12 drops, mandarin 8, bergamot 8, orange blossom absolute 4.\nHeart (40%): Turkish rose absolute 10, jasmine absolute 8, ylang ylang 6, mimosa absolute 4.\nBase (30%): patchouli 8, vetiver 5, tonka absolute 3, opoponax resinoid 3, vanilla absolute 4, white musk (galaxolide 50%) 6.\n\nMethod: weigh oils into a 30ml amber glass bottle, add alcohol to 30ml, shake 30 seconds, rest 24 hours, then macerate 4 weeks in a cool dark place, shaking twice a week. Filter through a coffee filter if cloudy, then rest 3 more days before wearing.\n\nSpray once on skin, wait 10 minutes: orange and bergamot sparkle first, rose-jasmine blooms, then patchouli-vanilla-musk settles warm and powdery for 6-8 hours.\n\nSafety: patch-test on your inner arm 24 hours before wearing; keep bergamot below 0.4% of the finished perfume (phototoxic in sun); never apply undiluted oils to skin; keep away from eyes and flame; label the bottle with the date."

assert len(ENTRY) <= 1500, 'entry must be <=1500 chars'

OUTPUT_PATH = Path("/output/entry.txt")

def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)

if __name__ == "__main__":
    main()
