# Running around the clock

My Minecraft worlds sleep when nobody is on. I decided against that for Palworld, because Pals at a base keep mining, farming and cooking while everyone is offline, but only while the server runs.

## Measuring it first

I compared two copies of the save taken 80 minutes apart on 26 December 2026, with nobody online in between. The first base gained 551 wheat, 112 flour and 450 baked berries, and the second gained 1,259 red berries. No worker was hungry, stressed or sick at the end. Stone and some berries went down because other workbenches used them up.

An empty main world with two bases used about a quarter of one processor core. Sleeping would save little and stop all of that work.

## When it may restart itself

Community advice is to restart a Palworld server every day because its memory use grows. I started with a nightly restart, then measured: after eight and a half hours, memory was far below the limit. The nightly job is now only a check. It restarts the server if memory is close to the limit or the server has stopped answering, and never while someone is playing. If it cannot read the memory use, it does nothing.

## Putting a world away

Groups move on to another world. A world left running with no visitors can go downhill, for example when a base runs out of food. A stopped world is frozen exactly as it was.

So a world can be *parked*. Parking refuses to work while anyone is online, or if the server cannot say whether anyone is. It then stops the server and keeps it stopped through reboots. While writing it I found that the update job would have started a stopped server again when the next game version came out. The job now leaves a stopped server alone. Bringing a world back starts it, waits until it answers, and then looks for an update.

[`examples/lifecycle.py`](../examples/lifecycle.py) shows these rules.

## Evidence and limits

Verified on 26 December 2026: the test world was parked, stayed off when the update job ran, and came back healthy, with the main world untouched. The memory restart has not been needed yet, so it is only unit-tested. Eighty minutes is a short measurement. An hourly record now runs, so I can check whole nights.

[Back to the overview](../README.md)
