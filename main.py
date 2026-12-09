import os

ENTRY = "Madam Moiselle-inspired 10ml: 8ml perfumer's alcohol + drops—top orange3 mandarin3 bergamot3 orange blossom2; heart Turkish rose4 jasmine3 ylang ylang2 mimosa2; base patchouli3 white musk4 vanilla3 vetiver1 tonka2 opoponax2. Macerate dark 14d, shake daily. Patch-test; flammable."


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters")
    for note in ("orange", "Turkish rose", "jasmine", "patchouli", "white musk"):
        if note not in ENTRY:
            raise ValueError(f"missing key note: {note}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
