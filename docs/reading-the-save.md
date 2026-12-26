# Reading progress from the save

I wanted two things: a current page about my progress that other tools can read, and an answer to whether the bases really work overnight. The server's own interface reports who is online and how fast it runs, but not what is in a chest.

## A copy, never the original

A small job copies the latest autosave and decodes the copy on another machine. It never writes to the server or asks the game for anything, so a mistake in it cannot damage the world. The decoder and the table of item names come from the community, and both are pinned to exact versions.

The save stores bases, chests and workers separately, linked only by identifiers inside binary blocks. The job follows those links to answer simple questions: which workers belong to this base, and what is in its storage?

## Finding out when I am away

The save has a field called "last online". It turned out to hold the time of the last *login*, so a six-hour session looked like six hours away. The job now treats me as offline while both that time and my character's position stay the same. The server log gives the exact moment I left.

Each hour it records both bases. When I come back, the progress page shows the net change in storage while I was away. Net is the important word: berries that Pals ate or cooked count as a loss, even though the base produced them.

[`examples/base_records.py`](../examples/base_records.py) shows the comparison.

## Evidence and limits

I ran the job on an older save that had already been summarised separately, and it gave the same level, base, storage and Pal counts. The save format belongs to the game and can change with any update. When it does, the job stops with an error and leaves the last good page in place.

[Back to the overview](../README.md)
