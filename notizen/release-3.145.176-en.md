# JamMan Card Tool 3.145.176 — the restart after updating

This version changes nothing in the way the tool works. It makes updating clean:

- **After updating, the tool restarts reliably** — including when it updated
  itself from an app bundle.
- **The message says what actually happened** if something fails: loading,
  installing, or the restart — no longer everything as »loading failed«.

**Note for older versions:** If you still use 3.145.175 or older, please install
once by hand (DMG or ZIP from this release). The self-update in those older
versions may stop with an error message during the restart — the new version is
installed anyway; after that, updating works cleanly.
