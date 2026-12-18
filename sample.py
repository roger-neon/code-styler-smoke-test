"""Synthetic study sessions for a Code Styler smoke test."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Session:
    topic: str
    minutes: int


def minutes_by_topic(sessions: list[Session]) -> dict[str, int]:
    """Return total study minutes for each normalized topic."""
    totals: dict[str, int] = {}

    for session in sessions:
        topic = session.topic.strip().casefold()
        if not topic or session.minutes <= 0:
            continue

        totals[topic] = totals.get(topic, 0) + session.minutes

    return totals


def format_summary(totals: dict[str, int]) -> str:
    """Sort topics by time spent, then by name."""
    if not totals:
        return "No study sessions recorded."

    ranked = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    lines = [f"{topic.title()}: {minutes} min" for topic, minutes in ranked]
    return "\n".join(lines)


def main() -> None:
    sessions = [
        Session("Python", 25),
        Session("Reading", 15),
        Session(" python ", 20),
        Session("Planning", 10),
    ]
    print(format_summary(minutes_by_topic(sessions)))


if __name__ == "__main__":
    main()
