# JamMan Card Tool 3.145.223 — Windows setup brings Python

- **The Windows setup now installs everything the tool needs.** It previously
  required Python 3 with tkinter and pyserial on the machine; if something was
  missing, the installer showed a dialog. The setup now includes its own Python
  runtime — the tool runs on Windows machines without Python.
- **Silent install:** the installer now runs without a prompt; the Python dialog is
  gone. Start menu and desktop shortcuts point to the new program.
- Operation is unchanged. The ZIP without installation and the command line still
  require Python; the other systems receive this version for consistency only.
