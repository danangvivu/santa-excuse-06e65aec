from pathlib import Path

LINE = (
    "Ho ho, Sam — your skateboard went to Sam 'Danger' Lee at No. 8; "
    "he's landed nine kickflips off my sleigh and won't return either "
    "until I land one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be one line of 1-200 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
