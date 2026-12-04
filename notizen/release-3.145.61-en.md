# JamMan Card Tool 3.145.61

## The JamMan Stereo gets its own limits

Two things set the Stereo apart from the Solo pedals — both are now handled:

**99 slots, not 200.** The Stereo takes **99 patches per memory** (internal and card), not
200. The tool now follows the device: Stereo 99, Solo XT and Solo HD 200. Above the limit you
get a clear message instead of a patch the pedal will not accept.

**Its own file format.** The Stereo's own files carry `SettingsVersion 1`, `AudioVersion 1`
and an `OriginID`. The tool's templates now write that for the Stereo; for Solo XT and Solo HD
the previous format stays, which the pedal accepted for our test patch.

## Windows 11 is verified

In a virtual machine using Microsoft's evaluation image (Windows 11 Enterprise, build 22621,
x64) the tool's self-test runs through: Python 3.12, Tk 8.6, audio checks clean; only MP3
conversion was missing because no ffmpeg was installed in the VM. **Pedal operation over USB**
is not verified on Windows 11 — the READMEs and the tool page say so.

## Still open

A patch written through a card reader still disappears when the card is inserted into the
Stereo. Whether the new format fixes that will be shown by the next test on the reporter's
device. Until then: **reading** card and internal memory works on the Stereo, **writing over
USB** stays locked.
