# JamMan Card Tool 3.145.175 — backups stay where they belong

This version changes nothing in the way the tool works. It makes backups more
reliable:

- **Backups on the second drive stay there.** If you have moved your backups to
  a second drive, they remain there.
- **No backup is lost when the drive is missing.** If it is not mounted, the
  tool saves locally — and as soon as the drive is back, the backups move over by
  themselves.
- This works on macOS, Linux and Windows.
