; Inno-Setup-Skript für das JamMan Card Tool (Windows)
;
; Anlaß 1.12.2026: Julius — »lässt sich auch ein komfortabler jamman installer für mac und
; win realisieren«. Bisher gab es nur ein ZIP zum Entpacken; der Nutzer musste selbst
; Verknüpfungen anlegen.
;
; Dieser Setup installiert in den Programmordner, legt Startmenü- und (auf Wunsch)
; Schreibtisch-Verknüpfung an, bringt einen Deinstallierer mit und prüft, ob Python 3
; vorhanden ist — ohne Python startet das Werkzeug nicht, und das soll der Installer
; sagen, nicht erst der Doppelklick.
;
; Datei ist UTF-8 MIT BOM — Inno liest die Umlaute sonst falsch.
;
; Bauen:  ISCC.exe /DAppVersion=3.145.6 tools\windows.iss
; Dateien müssen vorher im Ordner ..\paket\ liegen (macht der Bau-Ablauf).

[Setup]
AppId={{5B7D2E91-3C24-4F58-9A61-0D2E7C48B3F2}
AppName=JamMan Card Tool
AppVersion={#AppVersion}
AppVerName=JamMan Card Tool {#AppVersion}
AppPublisher=Julius Krause
AppPublisherURL=https://www.julius-k.de/tool/
AppSupportURL=https://github.com/Suilui1/jamman-card-tool/issues
; EIGENER BENUTZERORDNER, nicht Program Files (1.12.2026).
; Das Werkzeug aktualisiert sich selbst: es holt das neue ZIP und ersetzt seine
; Programmdateien. In »Program Files« dürfte es das nicht (kein Schreibrecht ohne
; Administrator), und die Selbstaktualisierung meldete »Die Programmdateien lassen sich
; hier nicht ersetzen«. Im Benutzerordner geht es ohne Nachfrage.
DefaultDirName={localappdata}\Programs\JamMan Card Tool
DefaultGroupName=JamMan Card Tool
DisableProgramGroupPage=yes
OutputDir=..\dist-installer
OutputBaseFilename=JamMan-Card-Tool-windows-setup
SetupIconFile=..\jamman.ico
UninstallDisplayIcon={app}\jamman.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
; Ohne Administratorrechte: der Installer schreibt nur in den eigenen Ordner.
PrivilegesRequired=lowest
; KEINE Wahl des Verwaltungsmodus (8.12.2026). Anlaß: Mit
; »PrivilegesRequiredOverridesAllowed=dialog« hat ein STILLER Lauf aus einer
; Aufgabe mit erhöhtem Konto den Verwaltungsmodus gewählt, sich mit /ALLUSERS
; neu gestartet und einmal nach Adminrechten gefragt (UAC). Das war im
; Windows-Beleg vom 8.12. zu sehen: »Administrative install mode: Yes«,
; Startmenü unter C:\ProgramData. Ein Doppelklick ist davon nicht betroffen
; (Manifest asInvoker), ein Selbstupdate aus dem Programm heraus aber schon.
; Ohne diese Zeile bleibt jeder Lauf im Benutzerprofil.
; Die Hülle ist eine PyInstaller-EXE; der Restart Manager kann sie nicht immer
; schließen. Der Installer beendet sie deshalb selbst (PrepareToInstall), der
; Deinstaller ebenso ([UninstallRun]).
CloseApplications=no
RestartApplications=no

[Languages]
Name: "german"; MessagesFile: "compiler:Languages\German.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
; Programmdateien — der Ordner ..\paket\ wird vom Bau-Ablauf gefüllt.
; Die Hülle (JamMan Card Tool.exe + _internal) bringt Python, Tk und pyserial
; mit; .jamman daneben bleibt der austauschbare Programmcode.
Source: "..\paket\JamMan Card Tool.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\paket\_internal\*"; DestDir: "{app}\_internal"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\paket\JamMan-Windows.bat"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\paket\starte-jamman.vbs"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\paket\jamman.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\paket\LICENSE"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\paket\README.de.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\paket\README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\paket\.jamman\*"; DestDir: "{app}\.jamman"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\paket\Hilfe-Help-Aide-Ayuda-帮助\*"; DestDir: "{app}\Hilfe"; Flags: ignoreversion recursesubdirs createallsubdirs

[UninstallDelete]
; 9.12.2026: Der Deinstaller ließ Programmreste stehen (.jamman mit
; __pycache__, sicherung-vor-update, app.alt, Logs) — der Ordner blieb.
; Diese Einträge nehmen sie mit. Die EINSTELLUNGEN des Nutzers
; (~/.jamman-werkzeug.cnf) bleiben ausdrücklich stehen.
Type: filesandordirs; Name: "{app}\.jamman"
Type: filesandordirs; Name: "{app}\sicherung-vor-update"
Type: filesandordirs; Name: "{app}\JamMan Card Tool.app.alt"
Type: filesandordirs; Name: "{app}\Hilfe"
Type: filesandordirs; Name: "{app}\Hilfe-Help-Aide-Ayuda-帮助"
; 10.12.2026: Zwei Dateien der Sicherungs-Automatik legt das Programm
; neben sich ab; ohne diese Einträge blieben sie (und damit der Ordner)
; nach der Deinstallation stehen.
Type: files; Name: "{app}\jamman_sicherung_nachziehen.py"
Type: files; Name: "{app}\jamman-sicherung-automatik.txt"
Type: files; Name: "{app}\jamman-start.log"
Type: files; Name: "{app}\JamMan Card Tool.desktop"
Type: files; Name: "{app}\jamman.icns"
Type: files; Name: "{app}\jamman.png"
Type: files; Name: "{app}\pyserial-nachinstallieren.bat"
Type: files; Name: "{app}\verknuepfung-anlegen.ps1"
Type: files; Name: "{app}\Verknuepfung-Linux.sh"
Type: files; Name: "{app}\Verknuepfung-macOS.command"
Type: files; Name: "{app}\Verknuepfung-Windows.bat"
Type: dirifempty; Name: "{app}"

[Icons]
; Die Hülle ist eine Fenster-EXE (keine Konsole). Alte Verknüpfungen auf die .vbs
; funktionieren weiter, weil JamMan-Windows.bat die Hülle zuerst startet.
Name: "{group}\JamMan Card Tool"; Filename: "{app}\JamMan Card Tool.exe"; WorkingDir: "{app}"; IconFilename: "{app}\jamman.ico"
Name: "{group}\Deinstallieren"; Filename: "{uninstallexe}"
Name: "{autodesktop}\JamMan Card Tool"; Filename: "{app}\JamMan Card Tool.exe"; WorkingDir: "{app}"; IconFilename: "{app}\jamman.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\JamMan Card Tool.exe"; Description: "{cm:LaunchProgram,JamMan Card Tool}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "taskkill.exe"; Parameters: "/F /IM ""JamMan Card Tool.exe"""; Flags: runhidden; RunOnceId: "BeendeApp"

[Code]
// Die Hülle ist eine PyInstaller-EXE. Der Restart Manager schließt solche Programme
// nicht zuverlässig; deshalb beendet der Installer sie vor dem Ersetzen selbst.
function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Ergebnis: Integer;
begin
  Exec('taskkill.exe', '/F /T /IM "JamMan Card Tool.exe"', '', SW_HIDE,
       ewWaitUntilTerminated, Ergebnis);
  Sleep(1200);
  if Exec('cmd.exe', '/c tasklist /FI "IMAGENAME eq JamMan Card Tool.exe" | find /I "JamMan Card Tool"',
          '', SW_HIDE, ewWaitUntilTerminated, Ergebnis) and (Ergebnis = 0) then
    Result := 'Das Programm »JamMan Card Tool« läuft noch und läßt sich nicht beenden. ' +
              'Bitte schließen Sie es von Hand (Fenster schließen) und starten Sie das Setup erneut.'
  else
    Result := '';
end;

// 10.12.2026: Der Ordner kann Reste enthalten, die der Installer nicht kennt —
// etwa den Hilfe-Ordner, den ein ZIP-Entpacker unter Windows mit falscher
// Kodierung angelegt hat (aus »帮助« wurde »σ╕«σè⌐«). Ein Eintrag in
// [UninstallDelete] trifft solche Namen nie. Darum wird beim Deinstallieren der
// ganze Programmordner entfernt; die Einstellungen des Nutzers liegen in seinem
// Profil (~/.jamman-werkzeug.cnf) und bleiben unberührt.
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usPostUninstall then
    DelTree(ExpandConstant('{app}'), True, True, True);
end;
