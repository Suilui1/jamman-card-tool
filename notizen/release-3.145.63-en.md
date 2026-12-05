# JamMan Card Tool 3.145.63

## Ejecting only affects the card

The »Eject card« button unmounts a **whole volume** (`diskutil eject`). If a folder on
another disk was opened instead of a JamMan card — for example a backup on an external
drive — that drive disappeared from the Finder.

Now only a volume that contains the folder `JamManSoloXT` is ejected. Anything else gets a
message and nothing happens. This applies in the window **and** on the command line; in the
window you are asked first.

## Not verified

- Ejecting a real card was not repeated (only the blocking of other volumes was tested).
