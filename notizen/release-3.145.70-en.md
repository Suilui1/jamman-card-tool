# 3.145.70 — FAT32 is recognised correctly on Linux

The card check reported a card formatted in the pedal as invalid on Linux: Linux calls
FAT32 »msdos« and the check only looked for »fat«. The card is now recognised correctly —
»msdos«, »vfat« and »msdosfs« count as FAT; exFAT remains excluded.

Test and demo cards no longer trigger a start-up backup: cards under the temp directory
are not backed up.

From 3.145.69: the card size and free space are measured correctly.
