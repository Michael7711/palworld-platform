# Updates and snapshots

## Following the official image

Players' games update through Steam, and an outdated server refuses them. The server therefore looks for a new official image regularly. It pins every image by digest, so what was tested is exactly what runs.

1. Download the new image while the old one keeps running.
2. Wait until nobody is online. If someone is playing, try again on the next run.
3. Stop cleanly, switch the pin and start.
4. Ask the server's own status interface whether it is healthy.
5. If it isn't, go back to the previous pin and record the failure.

Minecraft updates on my platform are rehearsed in an isolated lab first. I did not build that here. Palworld has one vendor image and no mods on this server, and a snapshot from minutes earlier is always available.

## Clean snapshots

Each world has its own virtual disk, and the storage host snapshots it every few minutes. A snapshot in the middle of a write could catch half a save. Before each one, the storage host asks the VM to save the world and freeze that disk's filesystem, takes the snapshot, and thaws it again.

Freezing a live disk is the dangerous part. If the job died in between, the game would hang. Before freezing, the job arms a timer inside the VM that thaws the disk regardless. My first run proved why that matters: the normal thaw failed because of a limitation in the virtualisation tools, and the job then cancelled the timer anyway. The disk stayed frozen for about two minutes. The server was stopped at the time, so nothing was lost. The job now cancels the timer only after it has confirmed the thaw, and I tested the timer on its own.

## Going back

A rollback stops the server, takes one more snapshot as an undo point, copies the chosen save back and starts the server. A separate backup server pulls a daily copy of the main world. The test world has no off-site copy, on purpose.

## Evidence and limits

A rollback was run on the test world and the server started again from it. The first off-site copy was checked against its source identifiers. Restoring a whole world from the off-site copy has not been tested yet, and neither has a version change that really fails its health check.

[Back to the overview](../README.md)
