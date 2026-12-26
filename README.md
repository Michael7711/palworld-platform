# Palworld platform

I run a small Palworld server for myself and a few friends on a virtual machine in my homelab. It is open from the internet through a relay as well as over a private VPN, follows game updates by itself and runs around the clock so the Pals keep working. This repository explains how I built it, what I measured, and where Palworld needed different answers from my [Minecraft platform](https://github.com/Michael7711/minecraft-platform).

[Homelab portfolio](https://github.com/Michael7711/homelab-portfolio) · [Personal portfolio](https://michael7711.github.io/) · [GitHub profile](https://github.com/Michael7711)

## Architecture

```mermaid
flowchart LR
    Internet["Players on the internet"]
    Friends["Players on the private VPN"]
    subgraph Edge["Cloud relay VM"]
        Gate["Isolated games gate<br/>closed at every boot"]
    end
    subgraph Home["Homelab VM · Docker"]
        Main["Main world"]
        Test["Test world"]
    end
    Storage["Storage host<br/>frequent snapshots"]
    Offsite["Separate backup server<br/>daily copy"]
    Internet --> Gate -->|overlay network| Main
    Friends --> Main
    Gate --> Test
    Friends --> Test
    Storage -. snapshots .-> Main
    Storage -. daily copy .-> Offsite
```

Palworld has no proxy like Minecraft's Velocity, so each world is its own server on its own port. The public path goes through a cloud relay, and the home connection is never published. The diagram shows roles rather than a network map. Products, addresses and the exact path are left out on purpose.

## Design topics

- [A small public door](docs/public-gate.md) — Forwarding game traffic from a tiny cloud VM without letting it disturb anything else that runs there.
- [Running around the clock](docs/always-on.md) — Why this server does not sleep when empty, when it is allowed to restart itself, and how a world nobody plays is put away.
- [Updates and snapshots](docs/updates-and-snapshots.md) — Following the official image with nobody online, going back when a version is unhealthy, and freezing the disk for a clean snapshot.
- [Reading progress from the save](docs/reading-the-save.md) — Measuring what the bases really produce overnight from a copy of the save file.

## Examples

[`examples/`](examples) holds two small Python modules I wrote for this case study. They show the rules for restarting, updating and parking a server, and for comparing two records of a base. They are not the production code. Run their tests with Python 3.11 or later:

```sh
python3 -m unittest discover -s tests -t .
```

The expected result is `OK` with 9 tests.

## Evidence and limits

The production code and its tests live in private repositories. Each design page says what has been observed in production and what is still unproven. This is a server for a handful of people, so nothing here has been tested with many players at once.

## Scope

This is a curated case study, not a deployment guide. Hostnames, addresses, providers, ports, schedules, resource limits, player data and access configuration are intentionally omitted. The server address is not published.

## Licence

Original documentation, diagrams and example code are available under the [MIT licence](LICENSE). Palworld is a trademark of Pocketpair, Inc. This project is not affiliated with Pocketpair.
