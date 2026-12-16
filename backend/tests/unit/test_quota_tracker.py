"""Unit tests for QuotaTracker TPM expiry and Groq duration header parsing."""

from __future__ import annotations

import pytest

from app.llm.providers.openai_compat import _parse_duration_seconds
from app.llm.registry import ProviderLimits, ResolvedProvider
from app.llm.router import QuotaTracker


def _fake_provider(*, tpm: int = 8000, rpd: int = 100, is_byok: bool = False) -> ResolvedProvider:
    return ResolvedProvider(
        id="groq_gpt_oss_120b",
        family="groq",
        kind="openai_compat",
        base_url="https://api.groq.com/openai/v1",
        model="openai/gpt-oss-120b",
        tier="free",
        price_per_mtok_eur=0.0,
        limits=ProviderLimits(rpm=30, tpm=tpm, rpd=rpd, checked_at="2026-12-16"),
        api_key="test-key",
        is_byok=is_byok,
    )


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("585ms", 0.585),
        ("12.5s", 12.5),
        ("1m30s", 90.0),
        ("1h2m3s", 3723.0),
        ("14m24s", 864.0),
        ("0s", 0.0),
        (None, None),
        ("", None),
        ("invalid", None),
        ("10s trailing", None),
    ],
)
def test_parse_duration_seconds(raw: str | None, expected: float | None) -> None:
    actual = _parse_duration_seconds(raw)
    if expected is None:
        assert actual is None
    else:
        assert actual is not None
        assert actual == pytest.approx(expected)


def test_quota_tracker_expires_remaining_tokens_after_reset_seconds() -> None:
    now = [100.0]
    tracker = QuotaTracker(clock=lambda: now[0])
    prov = _fake_provider()

    tracker.record_response(prov, remaining_tokens=500, reset_seconds=12.5)
    assert tracker.would_exceed(prov, estimated_tokens=1500) is True

    now[0] += 12.0
    assert tracker.would_exceed(prov, estimated_tokens=1500) is True

    now[0] += 0.5
    assert tracker.would_exceed(prov, estimated_tokens=1500) is False


def test_quota_tracker_defaults_to_60s_window_and_caps_ttl() -> None:
    now = [100.0]
    tracker = QuotaTracker(clock=lambda: now[0])
    prov = _fake_provider()

    # Without reset header -> expires after 60s
    tracker.record_response(prov, remaining_tokens=400)
    assert tracker.would_exceed(prov, estimated_tokens=1000) is True
    now[0] += 60.0
    assert tracker.would_exceed(prov, estimated_tokens=1000) is False

    # Oversized reset header is capped at 60s
    tracker.record_response(prov, remaining_tokens=400, reset_seconds=300.0)
    now[0] += 59.0
    assert tracker.would_exceed(prov, estimated_tokens=1000) is True
    now[0] += 1.0
    assert tracker.would_exceed(prov, estimated_tokens=1000) is False
