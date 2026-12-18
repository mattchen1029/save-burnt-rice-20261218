"""Write exactly three steps to rescue scorched rice."""

import os

STEPS = [
    "Don't stir or scrape: spoon pale top rice into a clean bowl, stopping above the scorch.",
    "Cover with a damp towel 5 minutes; fork-fluff gently so grains stay separate, not mushy.",
    "If smoky, rest bread on top under a lid 5 minutes to absorb odor; discard, serve.",
]
ENTRY = "\n".join(f"{i}. {step}" for i, step in enumerate(STEPS, 1))


def main() -> None:
    assert len(STEPS) == 3
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
