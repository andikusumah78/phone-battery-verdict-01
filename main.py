"""Phone Battery Verdict entry: writes one line to /output/entry.txt."""

import os

LINE = (
    "I'm at 3% because you filmed your lunch in 4K, stalked your ex, "
    "and treated every charger like a stranger."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.startswith("I'm at 3%")
    assert "4K" in LINE and "charger" in LINE
    assert LINE.endswith("like a stranger.")
    assert LINE.count("charger") == 1 and "stalked your ex" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
