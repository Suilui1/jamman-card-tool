# JamMan Card Tool 3.145.57

## Backups in the right place

If you have moved your backup folder elsewhere, you know this: the folder `JamMan-Sicherung`
sits in your home folder, next to it a Finder alias pointing to the external drive — and the
tool wrote into the local folder. Now it **follows the alias**, so backups end up where they
belong. If the drive is not mounted, it still saves locally; nothing is lost.

## The self-test cleans up after itself

The self-test checks the tool on a throwaway card — but it saved into the **real** backup
folder and left copies of the demo card there (22 GB for one user). It now works in its own
folder and removes what it creates.

## Demo copies are recognised

`jamman.py aufraeumen --ziel <folder> --schreiben` finds backups that only contain demo-card
data ("Prüfname", "Example 0") and removes them. Real backups are left untouched.

## How this release was checked

- **10 unit tests** check the rules and helpers of the program.
- **8 audio checks** run in the build with ffmpeg and ffprobe.
- **Linux:** the `.deb` is unpacked, its start command and metadata are checked, and the window is started under a virtual display.
- **Test card:** a card with two patches is created and read; the tool has to find both.
- **Homebrew:** the entry is updated during the release, so `brew install` works right away.
