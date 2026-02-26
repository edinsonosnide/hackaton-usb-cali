from collections import Counter, defaultdict
from datetime import date, datetime, time, timedelta, timezone
from statistics import mean

from app.models.common import FeedbackRating, PlatformTarget

KEYWORD_RULES: dict[str, tuple[str, str]] = {
    "hook": (
        "Strengthen first-frame hook",
        "Start with a direct problem statement in frame 1 and keep it under 8 words.",
    ),
    "cta": (
        "Clarify CTA wording",
        "Use one explicit CTA verb and avoid multiple CTA variants in the same draft.",
    ),
    "clarity": (
        "Improve copy clarity",
        "Use short sentences and remove vague claims before approval.",
    ),
    "brand": (
        "Tighten brand voice consistency",
        "Enforce workspace dos/donts checklist before moving item to in_review.",
    ),
    "format": (
        "Adjust format decisions",
        "Re-evaluate platform format spec (dimensions, duration, structure) before storyboard generation.",
    ),
    "length": (
        "Reduce content length",
        "Prefer shorter captions and fewer frames when completion signals are weak.",
    ),
}


def default_week_window() -> tuple[date, date]:
    today = datetime.now(timezone.utc).date()
    week_start = today - timedelta(days=6)
    return week_start, today


def to_utc_window(week_start: date, week_end: date) -> tuple[datetime, datetime]:
    start_dt = datetime.combine(week_start, time.min).replace(tzinfo=timezone.utc)
    end_exclusive = datetime.combine(week_end + timedelta(days=1), time.min).replace(tzinfo=timezone.utc)
    return start_dt, end_exclusive


def build_weekly_optimization(feedback_rows: list[dict]) -> dict:
    total = len(feedback_rows)
    rating_counts = Counter(row["human_rating"] for row in feedback_rows)
    rating_distribution = {
        FeedbackRating.good.value: rating_counts.get(FeedbackRating.good, 0),
        FeedbackRating.ok.value: rating_counts.get(FeedbackRating.ok, 0),
        FeedbackRating.bad.value: rating_counts.get(FeedbackRating.bad, 0),
    }
    bad_ratio = rating_distribution[FeedbackRating.bad.value] / total if total else 0.0

    metric_values: dict[str, list[float]] = defaultdict(list)
    platform_counts = Counter(row["target_platform"] for row in feedback_rows)
    reason_bag = " ".join(_collect_reason_text(row) for row in feedback_rows).lower()

    for row in feedback_rows:
        for metric_key, metric_value in (row["platform_metrics"] or {}).items():
            numeric = _to_number(metric_value)
            if numeric is not None:
                metric_values[metric_key].append(numeric)

    metric_averages = {key: round(mean(values), 4) for key, values in metric_values.items() if values}

    recommendations: list[dict] = []
    if bad_ratio >= 0.35:
        recommendations.append(
            {
                "title": "Increase pre-review quality threshold",
                "rule": "Require manual quality score >= 4.0 before submit-review for weak-performing drafts.",
                "reason": f"Bad rating ratio is {bad_ratio:.2f}.",
            }
        )

    for keyword, (title, rule) in KEYWORD_RULES.items():
        if keyword in reason_bag:
            recommendations.append({"title": title, "rule": rule, "reason": f"Detected keyword '{keyword}' in feedback."})

    if not recommendations:
        recommendations.append(
            {
                "title": "Keep current strategy and run one focused experiment",
                "rule": "Test one new hook style next week while keeping format and CTA stable.",
                "reason": "No dominant negative pattern detected.",
            }
        )

    return {
        "window": {"feedback_count": total},
        "rating_distribution": rating_distribution,
        "platform_distribution": {
            PlatformTarget.ig_reel.value: platform_counts.get(PlatformTarget.ig_reel, 0),
            PlatformTarget.ig_post.value: platform_counts.get(PlatformTarget.ig_post, 0),
            PlatformTarget.fb_post.value: platform_counts.get(PlatformTarget.fb_post, 0),
        },
        "metric_averages": metric_averages,
        "recommendations": recommendations[:5],
    }


def serialize_optimization_note(optimization: dict) -> str:
    lines = [
        "Weekly feedback optimization summary",
        f"- Feedback count: {optimization['window']['feedback_count']}",
        f"- Ratings: {optimization['rating_distribution']}",
        f"- Platforms: {optimization['platform_distribution']}",
        f"- Metric averages: {optimization['metric_averages']}",
        "- Recommended rule updates:",
    ]
    for recommendation in optimization["recommendations"]:
        lines.append(f"  - {recommendation['title']}: {recommendation['rule']} ({recommendation['reason']})")
    return "\n".join(lines)


def _collect_reason_text(row: dict) -> str:
    parts = [row.get("rating_reason") or "", row.get("improvement_notes") or ""]
    return " ".join(part.strip() for part in parts if part.strip())


def _to_number(value: object) -> float | None:
    if isinstance(value, (int, float)):
        return float(value)
    return None
