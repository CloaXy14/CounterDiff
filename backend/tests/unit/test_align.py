"""Section-aware pairing: quotes must never mix two plans that coexisted on the page."""

from __future__ import annotations

from app.diff.align import align
from app.diff.engine import run_diff
from app.ingest.demo_loader import load_scenario_snapshots
from app.ingest.extractor import Block


def _block(block_id: str, text: str, section: str) -> Block:
    return Block(
        block_id=block_id,
        url="https://rival.example/pricing",
        kind="bullet",
        section_path=["Plans", section],
        text=text,
        key=text.casefold(),
    )


def test_removed_plan_is_not_paired_with_a_plan_that_already_existed() -> None:
    before = [
        _block("a1", "Up to 10 users", "Free"),
        _block("a2", "Unlimited users", "Pro"),
    ]
    after = [_block("b1", "Minimum 10 seats", "Pro")]

    changes = align(before, after)

    assert all(
        change.before.section_path == change.after.section_path
        for change in changes
        if change.before is not None and change.after is not None
    )
    assert any(c.op == "removed" and c.before and c.before.block_id == "a1" for c in changes)


def test_renamed_plan_is_still_paired() -> None:
    changes = align(
        [_block("a1", "€15 per user / month", "Business")],
        [_block("b1", "€18 per user / month", "Scale")],
    )
    assert [change.op for change in changes] == ["modified"]


def test_s2_does_not_attribute_free_plan_limit_to_pro() -> None:
    chunks = run_diff(load_scenario_snapshots("s2_enterprise_pivot")).chunks
    free_limit = next(c for c in chunks if c.before_text == "Up to 10 users")
    seat_minimum = next(c for c in chunks if c.after_text == "Minimum 10 seats")
    assert free_limit.section_label.endswith("> Free")
    assert seat_minimum.section_label.endswith("> Pro")
    assert seat_minimum.before_text != "Up to 10 users"
