# 3.145.166 — the Windows update no longer asks for administrator rights

**No admin prompt any more.** Installing or updating the tool on Windows used to
bring up a Windows permission prompt ("Do you want to allow this app to make
changes to your device?"), and the installation went to all users of the
machine. Both are fixed: the setup stays in the current user's profile and no
longer asks.

It was the silent path that the tool uses when it updates itself. Double-clicking
the installer never asked for administrator rights.
