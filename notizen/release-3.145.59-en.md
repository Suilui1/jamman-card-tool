# JamMan Card Tool 3.145.59

## A new patch can now go to the end

Until now an imported patch always took the **first free slot**, so on a card with gaps it
ended up in the middle of the list and had to be searched for. On the first import the tool
now asks once where the new patch should go:

- **First free slot** — fills a gap, as before,
- **Append at the end** — highest used number plus one.

The answer is remembered, so the question appears only once. It can be changed later in the
settings file (`patch_platz`) or on the command line with `--am-ende`.

Two limits are built in: appending works only while **fewer than 200 slots** are used — that
is the pedal's limit per storage; beyond that a message appears instead of a patch outside the
range. And **existing patches are never renamed**: only the new folder gets a name. That is the
lesson from 26 Oct 2026, when renaming every folder made the pedal stop recognising patches.

**Verified on the pedal:** a patch placed at the end this way was written to a card holding
35 patches, the card was re-inserted into the pedal — the pedal shows slot 36 as used and
plays the tone, and the file stays intact. The test patch was deleted afterwards.

## The self-test reports its result

The self-test used to only print the audio check. It now **counts** findings, prints "no
findings" or their number at the end, and returns an exit code: 0 means green, 1 means a
finding. A run that prints "ERROR" anywhere can no longer pass — not even inside automation.

## Solo HD: verified facts only

For the JamMan Solo HD the table of evidence now lists only what was actually verified:
reading and writing on the card over USB. The earlier entry "verified like Solo XT" is gone —
our unit does identify itself as a Solo XT and carries its factory loops, but whether every
Solo HD does so is unresolved.

## Small print

- The self-test now checks the slot choice too (gap, end, limit 200) — on all three systems.
