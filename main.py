"""One-line excuse from an elevator that has kept count."""

from pathlib import Path

ENTRY = (
    "For 2,190 mornings, 8D poured his 7:15 coffee dregs into my door track; "
    "between floors there is no track to fill, only his cup left to hold."
)


def main() -> None:
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert not ENTRY.startswith(('"', "'")), "entry must not be wrapped in quotes"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        local = Path(__file__).resolve().with_name("entry.txt")
        local.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
