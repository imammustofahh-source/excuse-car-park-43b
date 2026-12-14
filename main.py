"""Funniest excuse for being late: left home early, then hid in the parked
car so arriving first would not look desperate, and walked in late anyway.
One concrete scene, specific departure time and minutes waited, and the
self-inflicted lateness lands as the closing turn, with no explanation.
"""
import os
from pathlib import Path

LINE = "Left home at 7:10, sat in the parked car 43 minutes so arriving first wouldn't look desperate — then walked in late."
CAP = 160


def validate() -> None:
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert len(LINE) <= 140, "keep safely under the assumed cap"
    for anchor in ("7:10", "43 minutes", "parked car", "desperate"):
        assert anchor in LINE, f"missing anchor: {anchor}"
    assert LINE.endswith("then walked in late."), "closing turn must land last"


def emit() -> None:
    validate()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    emit()
