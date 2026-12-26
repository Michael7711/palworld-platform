"""When a game server may restart, update or be put away.

A simplified example written for this case study. It shows the decision rules,
not the production code, which also stops the server cleanly and checks that
it is healthy afterwards.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Server:
    wanted: bool
    """The owner wants it running. A crashed server is still wanted; a parked one is not."""
    running: bool
    players: int | None
    """Players online, or None if the server does not answer."""
    memory_percent: float | None
    """Memory in use as a share of the limit, or None if unknown."""


def should_restart(server: Server, limit: float = 80.0) -> bool:
    """Nightly check: restart only for a reason, and never under a player."""
    if not server.wanted:
        return False
    if server.players is None:
        return True
    if server.players > 0 or server.memory_percent is None:
        return False
    return server.memory_percent >= limit


def should_update(server: Server, newer_version: bool) -> bool:
    """A new version must never start a server the owner has put away."""
    return server.wanted and newer_version and not server.players


def may_park(server: Server) -> bool:
    """Refuse when someone is online, and when a running server cannot say."""
    if server.players is None:
        return not server.running
    return server.players == 0
