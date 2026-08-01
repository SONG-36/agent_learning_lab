"""A0 Lesson 01: deterministic topic-based local search workflow."""

from __future__ import annotations


LOCAL_SEARCH_INDEX = {
    "car vacuum": [
        {
            "title": "Compact Car Vacuum",
            "url": "https://example.local/car-vacuum-1",
            "score": 0.92,
            "summary": "A compact vacuum designed for car interiors.",
        },
        {
            "title": "Portable Interior Cleaner",
            "url": "https://example.local/car-vacuum-2",
            "score": 0.78,
            "summary": "A portable cleaner for seats and floor mats.",
        },
        {
            "title": "Low Quality Vacuum Listing",
            "url": "https://example.local/car-vacuum-3",
            "score": 0.42,
            "summary": "A low-relevance result used for filtering tests.",
        },
    ],
    "steam cleaner": [
        {
            "title": "Handheld Steam Cleaner",
            "url": "https://example.local/steam-cleaner-1",
            "score": 0.86,
            "summary": "A handheld cleaner for small surfaces.",
        }
    ],
}


def validate_topic(topic: object) -> str:
    if not isinstance(topic, str):
        raise TypeError("topic must be a string")
    normalized = topic.strip()
    if not normalized:
        raise ValueError("topic cannot be empty")
    return normalized


def fake_search(topic: str) -> list[dict[str, object]]:
    return [dict(item) for item in LOCAL_SEARCH_INDEX.get(topic, [])]


def filter_results(results: list[dict[str, object]]) -> list[dict[str, object]]:
    return [dict(item) for item in results if item["score"] >= 0.7]


def format_output(
    topic: str,
    results: list[dict[str, object]],
) -> dict[str, object]:
    simplified = [
        {
            "title": result["title"],
            "url": result["url"],
            "summary": result["summary"],
        }
        for result in results
    ]
    return {
        "topic": topic,
        "source_type": "local_fixture",
        "result_count": len(results),
        "results": simplified,
    }


def run_workflow(topic: object) -> dict[str, object]:
    validated_topic = validate_topic(topic)
    search_results = fake_search(validated_topic)
    filtered_results = filter_results(search_results)
    return format_output(validated_topic, filtered_results)
