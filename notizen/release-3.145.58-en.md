# JamMan Card Tool 3.145.58

## The copy opens by itself

Copying the pedal's internal memory or card over USB used to take a second click and another
dialog. It is now **one action**: "Ins Hauptfenster holen …" fetches the patches and shows them
straight away, with the main window coming to the front. Next to it sits "Im Dateimanager
zeigen" once something has been fetched. Fetched copies are listed in slot order, just as on
the pedal.

## The target in one click

The target folder no longer has to be found by clicking through drives: "Sicherungsordner"
sets it to your relocated backup folder, and "Ziel ändern …" remains for anything else. A
second click on "Pedal über USB" brings the window back to the front.

## Backups follow the relocation — on every system

So far the tool only followed a Finder alias (macOS). It now resolves a symbolic link as well,
so Linux and Windows work the same way. The command line (`--ziel`, `--sicherung`) follows the
same rule; it used the fixed path as its default and created a local backup folder again when
the image check called it.

## Firmware: reset after the swap

Anyone writing firmware from one pedal to the other is now told **before** and **after**
writing: switch the pedal off and on, then reset it to the factory settings (hold STORE,
apply power, release STORE, press STORE, hold STORE until "buS" appears). The key sequence is
in the READMEs as well. Only then is the state clean.

## The self-test checks more

It now checks the relocation of the backup folder (link, alias, no relocation, missing target)
and the USB window's helper functions (resolve target, file manager, recognise copy). Its
control checks also work where no window is visible — for example in an SSH session on
Windows. The blind spot stays named: the USB window itself can only be checked by a human with
the pedal.
