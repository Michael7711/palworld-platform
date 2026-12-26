"""Compare hourly records of a base to see what it produced while the player was away.

A simplified example written for this case study.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Record:
    hour: float
    session: str
    """Login time and character position. Both stay the same while the player is offline."""
    stock: dict[str, int] = field(default_factory=dict)


def latest_absence(records: list[Record], least_hours: float = 1.0) -> tuple[Record, Record] | None:
    """First and last record of the newest offline stretch that is long enough."""
    runs: list[list[Record]] = []
    for record in records:
        if runs and runs[-1][0].session == record.session:
            runs[-1].append(record)
        else:
            runs.append([record])
    for run in reversed(runs):
        if run[-1].hour - run[0].hour >= least_hours:
            return run[0], run[-1]
    return None


def net_change(before: Record, after: Record) -> dict[str, int]:
    """Change per item, biggest first. Items used up count as losses."""
    items = {**before.stock, **after.stock}
    change = {name: after.stock.get(name, 0) - before.stock.get(name, 0) for name in items}
    return dict(sorted(((k, v) for k, v in change.items() if v), key=lambda x: -abs(x[1])))
