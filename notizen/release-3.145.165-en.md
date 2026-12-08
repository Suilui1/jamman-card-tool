# 3.145.165 — writing to the pedal, resuming a broken copy, and a measured downbeat

This release collects every change since 3.145.99.

**Writing to the pedal is now checked.** After each file the size on the pedal is
read back; if it does not match, the tool says so and stops writing. Before an
import it asks which memory the patch should go to (internal or SD card), and you
can pick the slot — an occupied slot is backed up first. If the connection drops,
no half-written patch is left behind; an interrupted slot is offered for deletion
the next time you connect.

**Fetching continues by itself after the cable is pulled.** The progress bar no
longer jumps back, an interruption is reported, and the window reconnects and
fetches only the missing files — a second time as well. The stop button now stays
in effect.

**Tempo and time signature.** The tempo is shown and saved with three decimals,
the measurement runs with a waiting window and without pre-filled values. Half
and double write the value into the field, and the range is 30 to 300 BPM. The
time signature is suggested, marked »(uncertain)« instead of being left out, and
the grouping tells 3/4 from 6/8 and 4/4 from 8/8 (on 20 recordings: 17 of 20
correct, previously 5).

**Loops with an intro.** If a loop does not start on the downbeat, the click now
starts at the measured downbeat instead of the beginning.

**Handling.** The help line at the bottom names only double-click, Esc and
right-click; a legend below explains the words in the »Playback« column. Esc
stops playback. Error messages are in plain language, the empty state explains
»copy« and »card«, and the short interruption notice now follows the selected
colour scheme.

**Thanks to Thomas** (issue #6): his report from a real JamMan Stereo under Linux
showed that »Import file« appeared to do nothing — the import dialog was opening
behind the main window. Thanks for the precise description — that is fixed in
this version.
