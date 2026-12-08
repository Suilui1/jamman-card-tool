# 3.145.166 — unter Windows fragt das Update nicht mehr nach Administratorrechten

**Kein Adminrechts-Fenster mehr.** Wer das Werkzeug unter Windows installiert
oder aktualisiert, bekam bisher eine Rückfrage von Windows (»Möchten Sie
zulassen, dass diese App Änderungen an Ihrem Gerät vornimmt?«), und die
Installation landete für alle Benutzer des Rechners. Beides ist behoben: Das
Setup bleibt im eigenen Benutzerprofil und fragt nicht mehr nach.

Betroffen war der stille Weg, den das Werkzeug beim Aktualisieren selbst
benutzt. Ein Doppelklick auf den Installer hat nie nach Adminrechten gefragt.
