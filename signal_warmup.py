"""
Coding warmup for AI Radar signal processing.

How to use:
1. Implement one TODO at a time.
2. Run: python practice/signal_warmup.py
3. Stop when the next TODO fails, then implement that function.

The exercises grow from tiny pure functions into a small main() flow:
raw input -> normalized signals -> dedupe -> ranked radar output.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Signal:
    title: str
    summary: str
    url: str
    source: str
    score: float


RAW_SIGNALS = [
    {
        "title": " Agent workflows move into production ",
        "content": "Teams are adding evals, logs, and approval steps to agent systems.",
        "url": "https://example.com/agents-prod",
        "source": "rss",
        "score": 82,
    },
    {
        "title": "",
        "summary": "Context engineering is becoming a repeatable platform concern.",
        "link": "https://example.com/context-platform",
        "source": "manual",
        "score": "71",
    },
    {
        "title": "Agent workflows move into production",
        "summary": "Duplicate item with a slightly different shape.",
        "url": "https://example.com/agents-prod",
        "source": "official",
        "score": 88,
    },
    {
        "summary": "A low-signal mention without enough strategic value.",
        "url": "",
        "source": "rss",
        "score": 32,
    },
]


def clean_text(value: object) -> str:
    """Return a trimmed string, using an empty string for None."""
    # TODO 1: implement this function.
    raise NotImplementedError


def coerce_score(value: object) -> float:
    """Convert numeric-looking values to float, otherwise return 0.0."""
    # TODO 2: implement this function.
    raise NotImplementedError


def build_title(raw: dict, fallback_index: int) -> str:
    """Use title when present; otherwise derive a short title from summary/content."""
    # TODO 3: implement this function.
    raise NotImplementedError


def normalize_signal(raw: dict, fallback_index: int) -> Signal:
    """Convert one raw dictionary into a Signal object."""
    # TODO 4: implement this function.
    raise NotImplementedError


def build_dedupe_key(signal: Signal) -> str:
    """Prefer URL-based identity; fall back to normalized title."""
    # TODO 5: implement this function.
    raise NotImplementedError


def dedupe_signals(signals: list[Signal]) -> list[Signal]:
    """Keep the first signal for each dedupe key."""
    # TODO 6: implement this function.
    raise NotImplementedError


def filter_high_value(signals: list[Signal], min_score: float = 60.0) -> list[Signal]:
    """Return only signals with score >= min_score."""
    # TODO 7: implement this function.
    raise NotImplementedError


def rank_signals(signals: list[Signal]) -> list[Signal]:
    """Return signals sorted by descending score."""
    # TODO 8: implement this function.
    raise NotImplementedError


def build_daily_radar(signals: list[Signal]) -> dict:
    """Build the final output shape used by the mini pipeline."""
    # TODO 9: implement this function.
    raise NotImplementedError


def run_pipeline(raw_items: list[dict]) -> dict:
    """Wire all functions together."""
    # TODO 10: implement this function.
    raise NotImplementedError


def main() -> None:
    radar = run_pipeline(RAW_SIGNALS)
    print(f"Signals selected: {radar['signal_count']}")
    for item in radar["signals"]:
        print(f"- [{item['score']}] {item['title']} ({item['source']})")


def _assert_equal(actual, expected, label: str) -> None:
    if actual != expected:
        raise AssertionError(f"{label}\nexpected: {expected!r}\nactual:   {actual!r}")


def run_warmup_checks() -> None:
    _assert_equal(clean_text(None), "", "TODO 1a clean_text handles None")
    _assert_equal(clean_text("  hello  "), "hello", "TODO 1b clean_text strips strings")
    _assert_equal(clean_text(123), "123", "TODO 1c clean_text converts non-strings")

    _assert_equal(coerce_score(82), 82.0, "TODO 2a coerce_score handles int")
    _assert_equal(coerce_score("71"), 71.0, "TODO 2b coerce_score handles numeric string")
    _assert_equal(coerce_score("nope"), 0.0, "TODO 2c coerce_score handles bad value")

    _assert_equal(
        build_title({"summary": "Context engineering is becoming important."}, 2),
        "Context engineering is becoming important.",
        "TODO 3 build_title derives from summary",
    )
    _assert_equal(build_title({}, 4), "Signal 4", "TODO 3 build_title fallback")

    first = normalize_signal(RAW_SIGNALS[0], 1)
    _assert_equal(first.title, "Agent workflows move into production", "TODO 4 title")
    _assert_equal(first.summary, RAW_SIGNALS[0]["content"], "TODO 4 summary")
    _assert_equal(first.score, 82.0, "TODO 4 score")

    _assert_equal(
        build_dedupe_key(first),
        "url::https://example.com/agents-prod",
        "TODO 5 URL key",
    )
    _assert_equal(
        build_dedupe_key(Signal("Hello World", "", "", "manual", 1)),
        "title::hello world",
        "TODO 5 title key",
    )

    normalized = [normalize_signal(item, idx) for idx, item in enumerate(RAW_SIGNALS, start=1)]
    deduped = dedupe_signals(normalized)
    _assert_equal(len(deduped), 3, "TODO 6 dedupe removes duplicate URL")

    selected = filter_high_value(deduped)
    _assert_equal(len(selected), 2, "TODO 7 filter_high_value removes low score")

    ranked = rank_signals(selected)
    _assert_equal([item.score for item in ranked], [82.0, 71.0], "TODO 8 rank desc")

    radar = build_daily_radar(ranked)
    _assert_equal(radar["signal_count"], 2, "TODO 9 daily radar count")
    _assert_equal(radar["signals"][0]["title"], ranked[0].title, "TODO 9 signal dict")

    full = run_pipeline(RAW_SIGNALS)
    _assert_equal(full["signal_count"], 2, "TODO 10 full pipeline count")
    _assert_equal(
        [item["title"] for item in full["signals"]],
        [
            "Agent workflows move into production",
            "Context engineering is becoming a repeatable platform concern.",
        ],
        "TODO 10 full pipeline order",
    )

    print("All warmup checks passed.")


if __name__ == "__main__":
    run_warmup_checks()
    main()
