# A small public door

Friends without the VPN join through a cloud relay. The relay VM is tiny, and when I designed this it already carried the public path for Minecraft, whose own safety checks insist that the machine does not forward traffic at all. A normal port forward would have broken them.

## Its own network inside the machine

The games gate lives in a separate network namespace with its own public address, its own overlay network client and its own firewall. Forwarding is switched on only inside that namespace. The rest of the machine keeps its rules, and the gate refuses to start if forwarding is on outside it. I later moved the gate to a different relay VM, and the namespace moved as one piece.

The gate can reach only the game ports of the game servers. It has no route to anything else in the homelab.

## Closed unless opened

The list of open games is empty at every boot. I open each game by name, and closing one cuts its existing connections straight away. Three limits apply while it is open:

- each player address has a limit on connections and packets
- all games together have a bandwidth limit, so they cannot fill the relay's link
- a watchdog closes the gate when the relay itself is under pressure, or closes one game when its server cannot be reached

The watchdog looks at processor, memory and disk pressure because an earlier Minecraft lag problem came from the relay running out of its processor allowance, not from the network.

## What this does not protect against

UDP gives no proof of who is sending, so these limits protect the relay and the home connection rather than guaranteeing that the game stays up during an attack. Closing the door is the intended result. The join password is the only check on who may play. I accept that for a server shared with friends.

## Evidence and limits

Verified in December 2026: the Minecraft gate's own checks passed before and after the games gate was installed next to it. I have joined and played through the public path. A real flood has not been tested.

[Back to the overview](../README.md)
