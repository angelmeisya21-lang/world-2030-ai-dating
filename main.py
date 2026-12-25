"""Entry: Funniest One-Line World Prediction for 2030.

Draft chosen by internal brainstorming (see BRAINSTORM.md in the work
folder): dating apps verify you are human, then the AIs flirt first.
Writes the one line to /output/entry.txt.
"""
import os

LINE = (
    "In 2030, dating apps will verify you're human, then your AI will "
    "flirt with their AI for three weeks before either of you is "
    "allowed to be disappointed in person."
)


DST = "/output/entry.txt"


def main() -> None:
    # Gate from the kit rules: UTF-8 text, 1-180 characters, not blank.
    if not LINE.strip() or not 1 <= len(LINE) <= 180:
        raise SystemExit(f"line is {len(LINE)} characters, gate is 1-180")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {DST} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
