"""Blueprint §6.8 metrics: median rationale length and rationale rejection count."""

from __future__ import annotations

import json

from app.core.audit import compute_cognitive_metrics
from app.db.models import AuditEventRow, DecisionRow, SignalRow


def _signal(sid: str) -> SignalRow:
    return SignalRow(
        id=sid,
        run_id="run_1",
        llm_json="{}",
        source_url="https://checkwise.example/pricing",
        section_label="Pricing",
        before_verification="verified_exact",
        after_verification="verified_exact",
        grounded=True,
        evidence_strength=0.9,
        evidence_label="strong",
        provider="replay",
        model="replay",
    )


def _decision(sid: str, rationale: str) -> DecisionRow:
    return DecisionRow(
        run_id="run_1",
        signal_id=sid,
        gut_verdict="threat",
        verdict="material_threat",
        stance="match",
        rationale=rationale,
        time_on_signal_ms=1000,
    )


def _saved(seq: int, sid: str, rejections: int | None) -> AuditEventRow:
    payload: dict[str, object] = {"signal_id": sid}
    if rejections is not None:
        payload["rationale_rejections"] = rejections
    return AuditEventRow(
        run_id="run_1",
        seq=seq,
        type="decision_saved",
        actor="founder",
        payload_json=json.dumps(payload),
        prev_hash="0",
        hash=str(seq),
    )


def test_median_rationale_length_and_rejections_take_max_per_signal() -> None:
    signals = [_signal("sig_01"), _signal("sig_02"), _signal("sig_03")]
    decisions = [
        _decision("sig_01", "a" * 30),
        _decision("sig_02", "b" * 50),
        _decision("sig_03", "c" * 100),
    ]
    events = [
        _saved(1, "sig_01", 2),
        _saved(2, "sig_01", 3),  # re-save in the same session: cumulative count, not additive
        _saved(3, "sig_02", 1),
        _saved(4, "sig_03", None),  # older clients send no count
    ]

    metrics = compute_cognitive_metrics(signals, decisions, events)

    assert metrics["rationale_median_chars"] == 50.0
    assert metrics["rationale_rejections"] == 4


def test_new_metrics_default_to_zero_without_decisions_or_events() -> None:
    metrics = compute_cognitive_metrics([], [])

    assert metrics["rationale_median_chars"] == 0.0
    assert metrics["rationale_rejections"] == 0
