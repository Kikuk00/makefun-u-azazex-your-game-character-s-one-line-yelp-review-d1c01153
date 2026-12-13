import os

LINE = "Two stars, both pity: skipped my deathbed cutscene, hoarded 231 potions 'just in case,' died to the tutorial slime, rage-quit. The case was me, bleeding."


def main():
    assert 1 <= len(LINE) <= 199
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
