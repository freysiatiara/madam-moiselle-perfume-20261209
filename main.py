import os

ENTRY = (
    "Madam Moiselle-inspired 10ml: 8ml perfumer's alcohol + drops\u2014"
    "top orange3 mandarin3 bergamot3 orange blossom2; "
    "heart Turkish rose4 jasmine3 ylang ylang2 mimosa2; "
    "base patchouli3 white musk4 vanilla3 vetiver1 tonka2 opoponax2. "
    "Macerate dark 14d, shake daily. Patch-test; flammable."
)


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
