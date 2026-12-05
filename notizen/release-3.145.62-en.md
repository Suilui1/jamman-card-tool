# JamMan Card Tool 3.145.62

## Restore a whole backup — and see what is in it

Restoring a complete backup used to be possible only from the command line. There is now a
button in the »Pedal via USB« window, and it shows what you are about to restore:

- **Selection:** every complete backup with its date and number of patches.
- **Title list:** all titles of the chosen backup, scrollable.
- **`+` in front of a title:** that slot is not on the card and will be created.
- **Saved first:** the current state is backed up automatically.

## Warning when the backup is older

Undoing a single patch can replace a newer recording with an older one. The tool now asks
explicitly instead of doing it silently.

## The audio import is visible

Fetching over USB opens a progress window of its own:

    Hole Ton 7 von 36 — Patch07 · 143.2 of 300.5 MB · about 12 min left

It shows progress **within** each recording, the amount transferred and an estimate. A
**Stop** button aborts cleanly and reports how many patches were fetched. Closing the window
asks first, so a run is never interrupted unnoticed.

## The working copy is named

The status line always shows:

    Kopie: 33 Patches, 33 mit Ton, 1.3 GB

so it is obvious at a glance whether a copy is complete.

## A clear message when the target is missing

If the fetch target is unreachable — for example a volume that is not mounted — the tool now
says so and falls back to an existing folder instead of failing with a system error.

## No more dead slots

When writing to the pedal the tool checks whether the folder is a patch at all
(`patch.xml`). If it is missing, it asks — such a slot cannot be read by the pedal. When
**deleting** a slot, a backup can be made first.

## Self-test extended

The self-test now also checks the target check, the list of complete backups and the state of
the working copy.

## Not verified

- The USB audio import was tested on the pedal, but not on Windows or Linux.
- Android is not affected (separate program).
