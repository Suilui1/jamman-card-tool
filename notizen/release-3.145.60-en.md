# JamMan Card Tool 3.145.60

## A truncated loop is noticed now

An audio track can be shorter than its own header claims. Until now the tool showed the length
from the header — and noticed nothing. That is exactly what happened on a JamMan Solo HD: two
factory loops were only one third present, the header still named the full length, and even the
manufacturer's software showed 17.9 seconds for 6 seconds of audio.

The tool now compares the header with the real file size. If a file is too short it says so in
the list, as a note above the columns and in the self-test:

> Audio track incomplete: 16269974 of 48809924 bytes — playback stops early

## The self-test reports what it found

The self-test now counts its findings — including those of the card. Before, it reported "no
findings" even when a loop on the card was broken. It ends with the result, and the exit code
is 0 (green) or 1 (finding).

## A new patch can go to the end

On import the tool asks once where the new patch should go:

- **First free slot** — fills a gap, as before,
- **Append at the end** — highest used number plus one.

The answer is remembered; on the command line use `--am-ende`. Appending works only while fewer
than 200 slots are used. Existing patches are **never** renamed — only the new folder gets a name.

**Verified on the pedal:** a patch placed at the end this way was written to a card holding 35
patches, the card was re-inserted into the JamMan Solo XT — the pedal shows slot 36 as used,
plays the tone, and the file stays intact.

## Solo HD: verified facts only

For the JamMan Solo HD the table of evidence now lists only what was verified: reading and
writing on the card over USB. Whether every Solo HD identifies itself as a Solo XT is unresolved.
